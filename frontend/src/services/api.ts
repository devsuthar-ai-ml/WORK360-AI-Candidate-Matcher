import axios from "axios";
import type { MatchResponse } from "../types";

const baseURL = import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000";

const apiClient = axios.create({
  baseURL,
  headers: {
    "Content-Type": "application/json"
  },
  timeout: 45000
});

export async function matchCandidates(
  job_description: string,
  top_k: number
): Promise<MatchResponse> {
  const response = await apiClient.post<MatchResponse>("/mike/match", {
    job_description,
    top_k
  });
  return response.data;
}
