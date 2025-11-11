import React, { useEffect, useState } from 'react';
import { useQuery } from '@tanstack/react-query';
import { ProgressBar, ResultPreview } from './ui';
import { documentApi } from '@/shared/api';
import type { ProcessingJobStatus } from '@/shared/api';

interface ProcessingWidgetProps {
  jobId?: string;
  onJobComplete?: () => void;
}

const ProcessingWidget: React.FC<ProcessingWidgetProps> = ({ jobId, onJobComplete }) => {
  const [refreshInterval, setRefreshInterval] = useState<number | false>(2000);

  const { data: jobStatus, isLoading } = useQuery<ProcessingJobStatus>({
    queryKey: ['job-status', jobId],
    queryFn: () => {
      if (!jobId) throw new Error('No job ID');
      return documentApi.getStatus(jobId);
    },
    enabled: !!jobId,
    refetchInterval: refreshInterval,
  });

  // Останавливаем polling когда задача завершена
  useEffect(() => {
    if (jobStatus?.status === 'completed' || jobStatus?.status === 'failed') {
      setRefreshInterval(false);
      if (jobStatus?.status === 'completed' && onJobComplete) {
        onJobComplete();
      }
    }
  }, [jobStatus?.status, onJobComplete]);

  const handleDownload = async (jId: string) => {
    try {
      const blob = await documentApi.downloadResult(jId);
      const resultFileName = `${jobStatus?.file_name.split('.')[0]}_result.${jobStatus?.file_format === 'PDF' ? 'xlsx' : 'md'}`;
      const { downloadFile } = await import('@/shared');
      downloadFile(blob, resultFileName);
    } catch (error) {
      console.error('Download error:', error);
    }
  };

  const handleDelete = async (jId: string) => {
    try {
      await documentApi.deleteJob(jId);
    } catch (error) {
      console.error('Delete error:', error);
    }
  };

  const processingTime =
    jobStatus?.started_at && jobStatus?.completed_at
      ? (new Date(jobStatus.completed_at).getTime() - new Date(jobStatus.started_at).getTime()) /
        1000
      : undefined;

  return (
    <div>
      <ProgressBar
        status={jobStatus?.status}
        progress={jobStatus?.progress}
        fileName={jobStatus?.file_name}
        fileFormat={jobStatus?.file_format}
        uploadedAt={jobStatus?.uploaded_at}
        startedAt={jobStatus?.started_at}
        completedAt={jobStatus?.completed_at}
        processingTime={processingTime}
        error={jobStatus?.error}
        isLoading={isLoading}
      />

      <ResultPreview
        jobId={jobId}
        fileName={jobStatus?.file_name}
        exportFormat={jobStatus?.file_format === 'PDF' ? 'xlsx' : 'md'}
        status={jobStatus?.status}
        onDownload={handleDownload}
        onDelete={handleDelete}
        isLoading={isLoading}
      />
    </div>
  );
};

export default ProcessingWidget;

