import React from 'react';
import { Card, Progress, Statistic, Row, Col, Space, Tag, Empty } from 'antd';
import { CheckCircleOutlined, CloseCircleOutlined, LoadingOutlined } from '@ant-design/icons';
import { STATUS_LABELS, formatDate, formatDuration } from '@/shared';

interface ProgressBarProps {
  status?: string;
  progress?: number;
  fileName?: string;
  fileFormat?: string;
  uploadedAt?: string;
  startedAt?: string;
  completedAt?: string;
  processingTime?: number;
  error?: string;
  isLoading?: boolean;
}

const ProgressBar: React.FC<ProgressBarProps> = ({
  status = 'pending',
  progress = 0,
  fileName,
  fileFormat,
  uploadedAt,
  startedAt,
  completedAt,
  processingTime,
  error,
  isLoading = false,
}) => {
  if (!fileName) {
    return <Empty description="Нет активной задачи" />;
  }

  const getStatusColor = (s: string) => {
    switch (s) {
      case 'completed':
        return 'success';
      case 'failed':
        return 'error';
      case 'processing':
        return 'processing';
      default:
        return 'default';
    }
  };

  const getStatusIcon = (s: string) => {
    switch (s) {
      case 'completed':
        return <CheckCircleOutlined style={{ color: '#52c41a' }} />;
      case 'failed':
        return <CloseCircleOutlined style={{ color: '#f5222d' }} />;
      case 'processing':
        return <LoadingOutlined style={{ color: '#1890ff' }} />;
      default:
        return null;
    }
  };

  return (
    <Card
      title={
        <Space>
          {getStatusIcon(status)}
          <span>Обработка документа</span>
        </Space>
      }
      style={{ marginBottom: '24px' }}
      loading={isLoading}
    >
      <div style={{ marginBottom: '24px' }}>
        <Row gutter={16} style={{ marginBottom: '16px' }}>
          <Col xs={24} sm={12}>
            <div style={{ wordBreak: 'break-all' }}>
              <strong>Файл:</strong> {fileName}
            </div>
          </Col>
          <Col xs={24} sm={12}>
            <div>
              <strong>Формат:</strong> {fileFormat}
            </div>
          </Col>
        </Row>

        <Row gutter={16} style={{ marginBottom: '16px' }}>
          <Col xs={24} sm={12}>
            <div>
              <strong>Статус:</strong> <Tag color={getStatusColor(status)}>{STATUS_LABELS[status]}</Tag>
            </div>
          </Col>
          <Col xs={24} sm={12}>
            <div>
              <strong>Прогресс:</strong> {progress}%
            </div>
          </Col>
        </Row>

        <Progress
          percent={progress}
          status={status === 'failed' ? 'exception' : status === 'completed' ? 'success' : 'active'}
          strokeColor={status === 'completed' ? '#52c41a' : '#1890ff'}
        />
      </div>

      <Row gutter={16}>
        <Col xs={24} sm={6}>
          <Statistic
            title="Загруженo"
            value={uploadedAt ? formatDate(uploadedAt) : '-'}
            valueStyle={{ fontSize: '12px' }}
          />
        </Col>
        <Col xs={24} sm={6}>
          <Statistic
            title="Начало"
            value={startedAt ? formatDate(startedAt) : '-'}
            valueStyle={{ fontSize: '12px' }}
          />
        </Col>
        <Col xs={24} sm={6}>
          <Statistic
            title="Завершено"
            value={completedAt ? formatDate(completedAt) : '-'}
            valueStyle={{ fontSize: '12px' }}
          />
        </Col>
        <Col xs={24} sm={6}>
          <Statistic
            title="Время"
            value={processingTime ? formatDuration(processingTime) : '-'}
            valueStyle={{ fontSize: '12px' }}
          />
        </Col>
      </Row>

      {error && (
        <div
          style={{
            marginTop: '16px',
            padding: '12px',
            background: '#fff2f0',
            border: '1px solid #ffccc7',
            borderRadius: '4px',
            color: '#f5222d',
          }}
        >
          <strong>Ошибка:</strong> {error}
        </div>
      )}
    </Card>
  );
};

export default ProgressBar;

