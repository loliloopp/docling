import { useState } from 'react';
import { QueryClientProvider } from '@tanstack/react-query';
import { Layout } from 'antd';
import { Header } from './shared/ui/components';
import UploadWidget from './widgets/upload-widget';
import ProcessingWidget from './widgets/processing-widget';
import StatsWidget from './widgets/stats-widget';
import { queryClient } from './shared/api/client';
import './App.css';

function App() {
  const [currentJobId, setCurrentJobId] = useState<string | undefined>();
  const [completedJobs, setCompletedJobs] = useState<string[]>([]);

  const handleJobCreated = (jobId: string) => {
    setCurrentJobId(jobId);
  };

  const handleJobComplete = () => {
    if (currentJobId) {
      setCompletedJobs((prev) => [...prev, currentJobId]);
    }
  };

  const handleResetAndNewJob = () => {
    setCurrentJobId(undefined);
  };

  return (
    <QueryClientProvider client={queryClient}>
      <Layout style={{ minHeight: '100vh' }}>
        <Header />
        <Layout.Content style={{ padding: '24px' }}>
          <div className="container">
            <div className="main-grid">
              {/* Upload Section */}
              <div className="upload-section">
                <div className="section-card upload-card">
                  <h2 className="section-title">📄 Upload Document</h2>
                  <UploadWidget onJobCreated={handleJobCreated} maxFileSize={50 * 1024 * 1024} />
                </div>
              </div>

              {/* Processing Section */}
              {currentJobId && (
                <div className="processing-section">
                  <div className="section-card processing-card">
                    <div className="processing-header">
                      <h2 className="section-title">⚙️ Processing</h2>
                      <button
                        className="reset-button"
                        onClick={handleResetAndNewJob}
                        title="Start new processing"
                      >
                        ✕
                      </button>
                    </div>
                    <ProcessingWidget jobId={currentJobId} onJobComplete={handleJobComplete} />
                  </div>
                </div>
              )}

              {/* Stats Section */}
              <div className="stats-section">
                <div className="section-card stats-card">
                  <h2 className="section-title">📊 Statistics</h2>
                  <StatsWidget />
                </div>
              </div>
            </div>
          </div>
        </Layout.Content>
      </Layout>
    </QueryClientProvider>
  );
}

export default App;
