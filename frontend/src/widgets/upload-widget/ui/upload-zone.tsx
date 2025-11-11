import React, { useState } from 'react';
import { Upload, message, Button, Space, Checkbox, Card, Select } from 'antd';
import { UploadOutlined, ClearOutlined, PlayCircleOutlined } from '@ant-design/icons';
import type { RcFile } from 'antd/es/upload';
import { DOCUMENT_FORMATS, FORMAT_LABELS } from '@/shared';

interface UploadZoneProps {
  onFileSelect: (file: File, enableVLM: boolean, outputFormat: string) => void;
  loading?: boolean;
  maxFileSize?: number;
}

const UploadZone: React.FC<UploadZoneProps> = ({
  onFileSelect,
  loading = false,
  maxFileSize = 100 * 1024 * 1024,
}) => {
  const [enableVLM, setEnableVLM] = useState(false);
  const [dragActive, setDragActive] = useState(false);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [outputFormat, setOutputFormat] = useState<string>('xlsx');

  const allowedFormats = Object.values(DOCUMENT_FORMATS);

  const validateFile = (file: File): boolean => {
    const ext = file.name.split('.').pop()?.toUpperCase() || '';

    if (!allowedFormats.includes(ext)) {
      message.error(
        `Формат .${ext} не поддерживается. Поддерживаемые: ${allowedFormats.join(', ')}`,
      );
      return false;
    }

    if (file.size > maxFileSize) {
      message.error(
        `Файл слишком большой. Максимум: ${Math.round(maxFileSize / 1024 / 1024)}MB`,
      );
      return false;
    }

    return true;
  };

  const handleDrop = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      const file = e.dataTransfer.files[0] as File;
      if (validateFile(file)) {
        setSelectedFile(file);
      }
    }
  };

  const handleStartProcessing = () => {
    if (!selectedFile) {
      message.warning('Пожалуйста, выберите файл');
      return;
    }
    onFileSelect(selectedFile, enableVLM, outputFormat);
  };

  const handleDragOver = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(true);
  };

  const handleDragLeave = (e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);
  };

  return (
    <Card style={{ marginBottom: '24px' }}>
      <div
        onDrop={handleDrop}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        style={{
          border: dragActive ? '2px dashed #667eea' : '2px dashed #d9d9d9',
          borderRadius: '8px',
          padding: '32px',
          textAlign: 'center',
          background: dragActive ? '#f0f5ff' : '#fafafa',
          transition: 'all 0.3s ease',
          cursor: 'pointer',
        }}
      >
        <Upload
          disabled={loading}
          maxCount={1}
          onChange={(info) => {
            const file = info.file.originFileObj as File;
            
            if (info.file.status === 'removed') {
              setSelectedFile(null);
            } else if (file && info.fileList.length > 0) {
              // Валидируем файл
              if (validateFile(file)) {
                setSelectedFile(file);
              } else {
                // Если файл не валидный, удаляем его из списка
                setSelectedFile(null);
              }
            }
          }}
          accept={allowedFormats.map((fmt) => `.${fmt.toLowerCase()}`).join(',')}
          className="ant-upload-drag"
        >
          <div style={{ marginBottom: '16px' }}>
            <UploadOutlined style={{ fontSize: '32px', color: '#667eea' }} />
          </div>
          <p style={{ fontSize: '16px', fontWeight: 'bold', marginBottom: '8px' }}>
            Перетащите документ сюда
          </p>
          <p style={{ fontSize: '12px', color: '#8c8c8c', marginBottom: '16px' }}>
            или нажмите для выбора файла
          </p>
          <p style={{ fontSize: '12px', color: '#8c8c8c', marginBottom: '8px' }}>
            Поддерживаемые форматы: {allowedFormats.join(', ')}
          </p>
          <p style={{ fontSize: '12px', color: '#8c8c8c' }}>
            Максимальный размер: {Math.round(maxFileSize / 1024 / 1024)}MB
          </p>
        </Upload>
      </div>

      <div style={{ marginTop: '24px' }}>
        {/* Output Format Selection */}
        <div style={{ marginBottom: '16px' }}>
          <label style={{ display: 'block', marginBottom: '8px', fontWeight: '500' }}>
            Формат выходного документа:
          </label>
          <Select
            value={outputFormat}
            onChange={(value) => setOutputFormat(value)}
            disabled={loading || !selectedFile}
            style={{ width: '100%' }}
            options={[
              { label: 'Excel (XLSX)', value: 'xlsx' },
              { label: 'Word (DOCX)', value: 'docx' },
              { label: 'Markdown (MD)', value: 'md' },
            ]}
          />
        </div>

        {/* VLM Checkbox */}
        <Checkbox
          checked={enableVLM}
          onChange={(e) => setEnableVLM(e.target.checked)}
          disabled={loading || !selectedFile}
          style={{ marginBottom: '16px', display: 'block' }}
        >
          Использовать VLM для дополнительного анализа документа
        </Checkbox>

        {/* Selected File Info */}
        {selectedFile && (
          <div style={{
            padding: '12px',
            marginBottom: '16px',
            background: '#f0f5ff',
            borderRadius: '4px',
            fontSize: '14px',
          }}>
            ✓ Выбран файл: <strong>{selectedFile.name}</strong> ({(selectedFile.size / 1024 / 1024).toFixed(2)}MB)
          </div>
        )}
      </div>

      <Space style={{ width: '100%' }}>
        <Button
          type="primary"
          size="large"
          icon={<PlayCircleOutlined />}
          onClick={handleStartProcessing}
          disabled={loading || !selectedFile}
          loading={loading}
          style={{ flex: 1 }}
        >
          Начать обработку
        </Button>
        <Button
          icon={<ClearOutlined />}
          onClick={() => {
            setSelectedFile(null);
            setEnableVLM(false);
            setOutputFormat('xlsx');
          }}
          disabled={loading}
        >
          Сбросить
        </Button>
      </Space>
    </Card>
  );
};

export default UploadZone;


