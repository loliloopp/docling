import React from 'react';
import { Layout, Space, Button, Tooltip } from 'antd';
import { FileTextOutlined, GithubOutlined, QuestionCircleOutlined } from '@ant-design/icons';

const Header: React.FC = () => {
  return (
    <Layout.Header
      style={{
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
        padding: '0 24px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
      }}
    >
      <Space size="large" style={{ color: 'white' }}>
        <FileTextOutlined style={{ fontSize: '24px' }} />
        <h1 style={{ margin: 0, fontSize: '20px', fontWeight: 'bold' }}>
          Docling Document Processor
        </h1>
      </Space>

      <Space>
        <Tooltip title="Помощь">
          <Button
            type="text"
            icon={<QuestionCircleOutlined />}
            style={{ color: 'white' }}
            onClick={() => {
              alert(
                'Docling Document Processor\n\nPDF → Excel (с таблицами)\nОстальные форматы → Markdown (для RAG)\n\nПоддерживаемые форматы:\nPDF, DOCX, XLSX, PPTX, PNG, JPG, JPEG, TIFF',
              );
            }}
          />
        </Tooltip>
        <Tooltip title="GitHub">
          <Button
            type="text"
            icon={<GithubOutlined />}
            style={{ color: 'white' }}
            onClick={() => window.open('https://github.com/docling-project/docling')}
          />
        </Tooltip>
      </Space>
    </Layout.Header>
  );
};

export default Header;

