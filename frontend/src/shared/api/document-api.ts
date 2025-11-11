import client from './client';

export interface ProcessingJobStatus {
  job_id: string;
  status: string;
  progress: number;
  file_name: string;
  file_format: string;
  uploaded_at: string;
  started_at: string | null;
  completed_at: string | null;
  error: string | null;
}

export interface StatsResponse {
  total_processed: number;
  total_succeeded: number;
  total_failed: number;
  by_format: Record<string, number>;
  avg_processing_time: number;
  success_rate: number;
}

export interface FormatsResponse {
  supported: string[];
  max_file_size: number;
}

export interface UploadResponse {
  job_id: string;
  status: string;
  message: string;
}

export const documentApi = {
  async uploadDocument(file: File, enableVLM: boolean = false, outputFormat: string = 'xlsx'): Promise<UploadResponse> {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('enable_vlm', String(enableVLM));
    formData.append('output_format', outputFormat);

    const response = await client.post<UploadResponse>('/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    });
    return response.data;
  },

  async getStatus(jobId: string): Promise<ProcessingJobStatus> {
    const response = await client.get<ProcessingJobStatus>(`/status/${jobId}`);
    return response.data;
  },

  async downloadResult(jobId: string): Promise<Blob> {
    const response = await client.get(`/download/${jobId}`, {
      responseType: 'blob',
    });
    return response.data;
  },

  async getStats(): Promise<StatsResponse> {
    const response = await client.get<StatsResponse>('/stats');
    return response.data;
  },

  async getFormats(): Promise<FormatsResponse> {
    const response = await client.get<FormatsResponse>('/formats');
    return response.data;
  },

  async deleteJob(jobId: string): Promise<void> {
    await client.delete(`/job/${jobId}`);
  },
};

