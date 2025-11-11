import React from 'react';
import { useQuery } from '@tanstack/react-query';
import { Spin, Empty, Alert } from 'antd';
import StatsCards from './ui/stats-cards';
import { documentApi } from '@/shared/api';
import type { StatsResponse } from '@/shared/api';

const StatsWidget: React.FC = () => {
  const { data: stats, isLoading, error, refetch } = useQuery<StatsResponse>({
    queryKey: ['stats'],
    queryFn: () => documentApi.getStats(),
    refetchInterval: 5000, // Refresh every 5 seconds
  });

  if (isLoading) {
    return <Spin size="large" />;
  }

  if (error) {
    return (
      <Alert
        message="Ошибка при загрузке статистики"
        description={error instanceof Error ? error.message : 'Неизвестная ошибка'}
        type="error"
        showIcon
      />
    );
  }

  if (!stats) {
    return <Empty description="Нет данных" />;
  }

  return (
    <div>
      <StatsCards
        totalProcessed={stats.total_processed}
        totalSucceeded={stats.total_succeeded}
        totalFailed={stats.total_failed}
        avgProcessingTime={stats.avg_processing_time}
        successRate={stats.success_rate}
      />
    </div>
  );
};

export default StatsWidget;

