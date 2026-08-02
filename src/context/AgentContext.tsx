import React, { createContext, useContext, useState, useCallback } from "react";
import axios from "axios";
import type { AgentContextState, AgentRequest, AgentResult } from "@/types/agent";

const AgentContext = createContext<AgentContextState | null>(null);

export function AgentProvider({ children }: { children: React.ReactNode }) {
  const [request, setRequest] = useState<AgentRequest>({
    repo_url: "",
    team_name: "",
    leader_name: "",
  });
  const [result, setResult] = useState<AgentResult | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const runAgent = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    setResult(null);

    try {
      // Validate inputs
      if (!request.repo_url || !request.repo_url.startsWith('https://github.com/')) {
        throw new Error('Please provide a valid GitHub repository URL');
      }
      if (!request.team_name || request.team_name.trim() === '') {
        throw new Error('Please provide a team name');
      }
      if (!request.leader_name || request.leader_name.trim() === '') {
        throw new Error('Please provide a leader name');
      }

      const apiUrl = import.meta.env.VITE_API_URL || "http://localhost:8000";
      
      console.log(`[AgentContext] Calling API: ${apiUrl}/run-agent`);
      console.log('[AgentContext] Request:', request);

      // Call the REAL API with proper error handling
      const response = await axios.post<AgentResult>(
        `${apiUrl}/run-agent`,
        request,
        { 
          timeout: 300000, // 5 minutes timeout
          headers: {
            'Content-Type': 'application/json',
          }
        }
      );

      console.log('[AgentContext] Success! Response:', response.data);
      setResult(response.data);
      
    } catch (err: any) {
      console.error('[AgentContext] Error:', err);
      
      // Handle specific error types
      if (err.code === 'ECONNREFUSED') {
        setError(`❌ Backend server is not running. Please start the backend with: cd backend && python -m uvicorn main:app --reload`);
      } else if (err.response?.status === 400) {
        setError(`❌ Invalid request: ${err.response?.data?.detail || 'Bad request'}`);
      } else if (err.response?.status === 500) {
        setError(`❌ Server error: ${err.response?.data?.detail || 'Internal server error'}`);
      } else if (err.message?.includes('timeout')) {
        setError(`❌ Request timeout: The agent took too long to process this repository (>5 min). Try a smaller repository.`);
      } else if (err.message) {
        setError(`❌ Error: ${err.message}`);
      } else {
        setError(`❌ Unknown error occurred. Check console for details.`);
      }
      
      // DO NOT fall back to mock data - show the real error
      setResult(null);
    } finally {
      setIsLoading(false);
    }
  }, [request]);

  const resetResult = useCallback(() => {
    setResult(null);
    setError(null);
  }, []);

  return (
    <AgentContext.Provider
      value={{ request, result, isLoading, error, setRequest, runAgent, resetResult }}
    >
      {children}
    </AgentContext.Provider>
  );
}

export function useAgent() {
  const ctx = useContext(AgentContext);
  if (!ctx) throw new Error("useAgent must be used within AgentProvider");
  return ctx;
}
