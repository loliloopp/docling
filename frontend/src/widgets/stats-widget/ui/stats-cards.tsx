import React from 'react';
import { Row, Col, Card, Statistic } from 'antd';
import {
  FileTextOutlined,
  CheckCircleOutlined,
  CloseCircleOutlined,
  ClockCircleOutlined,
} from '@ant-design/icons';
import { formatDuration } from '@/shared';

interface StatsCardsProps {
  totalProcessed?: number;
  totalSucceeded?: number;
  totalFailed?: number;
  avgProcessingTime?: number;
  successRate?: number;
}

const StatsCards: React.FC<StatsCardsProps> = ({
  totalProcessed = 0,
  totalSucceeded = 0,
  totalFailed = 0,
  avgProcessingTime = 0,
  successRate = 0,
}) => {
  return (
    <Row gutter={[16, 16]} style={{ marginBottom: '24px' }}>
      <Col xs={24} sm={12} lg={6}>
        <Card>
          <Statistic
            title="Всего обработано"
            value={totalProcessed}
            prefix={<FileTextOutlined />}
            valueStyle={{ color: '#1890ff' }}
          />
        </Card>
      </Col>

      <Col xs={24} sm={12} lg={6}>
        <Card>
          <Statistic
            title="Успешно"
            value={totalSucceeded}
            prefix={<CheckCircleOutlined />}
            valueStyle={{ color: '#52c41a' }}
          />
        </Card>
      </Col>

      <Col xs={24} sm={12} lg={6}>
        <Card>
          <Statistic
            title="Ошибок"
            value={totalFailed}
            prefix={<CloseCircleOutlined />}
            valueStyle={{ color: '#f5222d' }}
          />
        </Card>
      </Col>

      <Col xs={24} sm={12} lg={6}>
        <Card>
          <Statistic
            title="Среднее время"
            value={formatDuration(avgProcessingTime)}
            prefix={<ClockCircleOutlined />}
            valueStyle={{ color: '#faad14', fontSize: '14px' }}
          />
        </Card>
      </Col>

      <Col xs={24}>
        <Card>
          <div>
            <strong>Процент успеха:</strong>
            <div style={{ marginTop: '8px' }}>
              <div
                style={{
                  width: '100%',
                  height: '24px',
                  background: '#f0f0f0',
                  borderRadius: '4px',
                  overflow: 'hidden',
                }}
              >
                <div
                  style={{
                    width: `${Math.min(successRate, 100)}%`,
                    height: '100%',
                    background: 'linear-gradient(90deg, #52c41a, #95de64)',
                    transition: 'width 0.3s ease',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    color: 'white',
                    fontSize: '12px',
                    fontWeight: 'bold',
                  }}
                >
                  {Math.round(successRate)}%
                </div>
              </div>
            </div>
          </div>
        </Card>
      </Col>
    </Row>
  );
};

export default StatsCards;

