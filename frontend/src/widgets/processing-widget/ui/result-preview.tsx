import React from 'react';
import { Card, Button, Space, Empty, message } from 'antd';
import { DownloadOutlined, DeleteOutlined } from '@ant-design/icons';
import { downloadFile } from '@/shared';

interface ResultPreviewProps {
  jobId?: string;
  fileName?: string;
  exportFormat?: string;
  status?: string;
  onDownload?: (jobId: string) => void;
  onDelete?: (jobId: string) => void;
  isLoading?: boolean;
}

const ResultPreview: React.FC<ResultPreviewProps> = ({
  jobId,
  fileName,
  exportFormat,
  status,
  onDownload,
  onDelete,
  isLoading = false,
}) => {
  if (!fileName || status !== 'completed') {
    return null;
  }

  const resultFileName = `${fileName.split('.')[0]}_result.${exportFormat}`;

  return (
    <Card
      title="Результат обработки"
      style={{ marginTop: '24px' }}
      loading={isLoading}
    >
      <div style={{ marginBottom: '16px' }}>
        <p>
          <strong>Файл результата:</strong> {resultFileName}
        </p>
        <p>
          <strong>Формат:</strong> {exportFormat?.toUpperCase() || '-'}
        </p>
        {exportFormat === 'xlsx' && (
          <p style={{ fontSize: '12px', color: '#8c8c8c' }}>
            PDF документ преобразован в Excel с сохранением таблиц
          </p>
        )}
        {exportFormat === 'md' && (
          <p style={{ fontSize: '12px', color: '#8c8c8c' }}>
            Документ парсен в формат Markdown для использования в RAG системах
          </p>
        )}
      </div>

      <Space>
        <Button
          type="primary"
          icon={<DownloadOutlined />}
          onClick={() => {
            if (jobId && onDownload) {
              onDownload(jobId);
            }
          }}
          loading={isLoading}
        >
          Скачать результат
        </Button>
        <Button
          danger
          icon={<DeleteOutlined />}
          onClick={() => {
            if (jobId && onDelete) {
              onDelete(jobId);
              message.info('Файлы удалены');
            }
          }}
          disabled={isLoading}
        >
          Удалить
        </Button>
      </Space>
    </Card>
  );
};

export default ResultPreview;

