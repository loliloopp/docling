import React, { useState } from 'react';
import { message } from 'antd';
import { UploadZone } from './ui';
import { documentApi } from '@/shared';

interface UploadWidgetProps {
  onJobCreated: (jobId: string) => void;
  maxFileSize?: number;
}

const UploadWidget: React.FC<UploadWidgetProps> = ({ onJobCreated, maxFileSize }) => {
  const [loading, setLoading] = useState(false);

  const handleFileSelect = async (file: File, enableVLM: boolean, outputFormat: string) => {
    try {
      setLoading(true);

      const response = await documentApi.uploadDocument(file, enableVLM, outputFormat);
      message.success(response.message);
      onJobCreated(response.job_id);
    } catch (error) {
      const errorMessage = error instanceof Error ? error.message : 'Ошибка при загрузке';
      message.error(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  return <UploadZone onFileSelect={handleFileSelect} loading={loading} maxFileSize={maxFileSize} />;
};

export default UploadWidget;

