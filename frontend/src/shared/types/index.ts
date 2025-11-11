export interface ProcessingJob {
  id: string;
  name: string;
  format: string;
  size: number;
  status: string;
  progress: number;
  uploadedAt: string;
  startedAt?: string;
  completedAt?: string;
  resultFile?: string;
  exportFormat?: string;
  error?: string;
}

export interface UploadState {
  loading: boolean;
  error?: string;
  progress: number;
}

export interface ProcessingState {
  jobs: Map<string, ProcessingJob>;
  currentJobId?: string;
}

