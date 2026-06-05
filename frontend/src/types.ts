export interface JDStructured {
  role: string;
  skills: string[];
  experience_min: number;
  experience_max: number;
  location: string;
}

export interface CandidateMatch {
  id: string;
  name: string;
  email: string;
  role: string;
  skills: string[];
  experience_years: number;
  location: string;
  semantic_score: number;
  skill_score: number;
  experience_score: number;
  location_score: number;
  final_score: number;
  matched_skills: string[];
  missing_skills: string[];
  confidence: "High" | "Medium" | "Low";
  rationale: string;
}

export interface MatchResponse {
  status: string;
  processing_time: string;
  candidates_evaluated: number;
  jd_summary: JDStructured;
  matches: CandidateMatch[];
}
