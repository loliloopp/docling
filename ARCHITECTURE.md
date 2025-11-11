# 🏗️ Architecture Overview

Детальное описание архитектуры Docling Document Processor.

## 🎯 Высокоуровневая Архитектура

```
┌──────────────────────────────────────────────────────────────┐
│                   FRONTEND (React/TS)                        │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ Upload Widget  │ Processing Widget │ Stats Widget     │ │
│  └────────────────────────────────────────────────────────┘ │
│                         │ HTTP/REST                          │
│  ┌────────────────────────────────────────────────────────┐ │
│  │ React Query (Caching & State Management)              │ │
│  └────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────┘
                         ↓
           ╔══════════════════════════════════════╗
           ║ Axios HTTP Client (Interceptors)     ║
           ╚══════════════════════════════════════╝
                         ↓
┌──────────────────────────────────────────────────────────────┐
│                  BACKEND (FastAPI/Python)                    │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                 REST API (Routes)                      │ │
│  │  POST /upload, GET /status/{id}, GET /download/{id} │ │
│  └────────────────────────────────────────────────────────┘ │
│                         │                                    │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              Job Manager (In-Memory)                  │ │
│  │  • Track processing status                           │ │
│  │  • Manage background tasks                           │ │
│  └────────────────────────────────────────────────────────┘ │
│                         │                                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │            Docling Service                          │   │
│  │  • DocumentConverter                                │   │
│  │  • Table extraction                                 │   │
│  │  • Document parsing                                 │   │
│  └─────────────────────────────────────────────────────┘   │
│                         │                                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │            Export Service                           │   │
│  │  • PDF → XLSX (pandas)                              │   │
│  │  • Documents → Markdown                             │   │
│  └─────────────────────────────────────────────────────┘   │
│                         │                                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │            File Manager                             │   │
│  │  • Save uploads                                     │   │
│  │  • Save results                                     │   │
│  │  • Cleanup old files                                │   │
│  └─────────────────────────────────────────────────────┘   │
│                         │                                    │
│                    File System                               │
│         (uploads/, results/, logs/)                         │
└──────────────────────────────────────────────────────────────┘
```

## 📊 Data Flow Diagram

### Upload & Processing Flow

```
User Action
    ↓
[Frontend] Upload Form
    ↓
Frontend validates file
    ├─ Check extension
    ├─ Check file size
    └─ Check MIME type
    ↓
POST /api/upload
    ↓
[Backend] Route Handler
    ├─ Validate file again
    ├─ Generate job_id
    ├─ Save uploaded file
    └─ Create job in JobManager
    ↓
Start Background Task
    ├─ Get DocumentConverter
    ├─ Parse document
    ├─ Extract tables (if PDF)
    ├─ Determine export format
    ├─ Export to XLSX or MD
    └─ Save result file
    ↓
[Frontend] Poll Status (every 2s)
    ├─ GET /api/status/{job_id}
    ├─ Update progress bar
    ├─ Show completion when ready
    └─ Enable download button
    ↓
User Downloads Result
    ├─ GET /api/download/{job_id}
    └─ Browser downloads file
```

### In-Memory Storage Structure

```python
_jobs_storage = {
    "job_uuid_1234": {
        "job_id": "job_uuid_1234",
        "status": "completed",  # pending, processing, completed, failed
        "progress": 100,
        "file_name": "document.pdf",
        "file_format": "PDF",
        "file_path": "/app/uploads/job_uuid_1234/document.pdf",
        "enable_vlm": False,
        "uploaded_at": datetime(...),
        "started_at": datetime(...),
        "completed_at": datetime(...),
        "result_file": "document_result.xlsx",
        "export_format": "xlsx",
        "error": None,
    },
    # ... more jobs
}
```

## 🔌 API Layer

### Endpoint Architecture

```
POST /api/upload
├─ Input: File + metadata
├─ Validation:
│  ├─ File extension
│  ├─ File size
│  └─ MIME type
├─ Processing:
│  ├─ Generate job_id
│  ├─ Save file
│  └─ Create job entry
└─ Output: {job_id, status, message}

GET /api/status/{job_id}
├─ Input: job_id
├─ Processing:
│  └─ Lookup job in storage
└─ Output: ProcessingJobStatus

GET /api/download/{job_id}
├─ Input: job_id
├─ Validation:
│  ├─ Job exists
│  └─ Status is completed
├─ Processing:
│  └─ Load result file
└─ Output: File stream

GET /api/stats
├─ Processing:
│  ├─ Count total jobs
│  ├─ Count succeeded/failed
│  ├─ Calculate avg time
│  └─ Calculate success rate
└─ Output: StatsResponse

GET /api/formats
├─ Output: List of supported formats
└─ Max file size

DELETE /api/job/{job_id}
├─ Processing:
│  └─ Delete job files
└─ Output: Success message
```

## 🧩 Component Architecture

### Frontend Components Tree

```
App
├─ Layout (Ant Design)
├─ Header
│  ├─ Title
│  └─ Help & Links
├─ Content
│  └─ Main Grid
│     ├─ Upload Section
│     │  ├─ UploadWidget
│     │  │  └─ UploadZone (drag & drop)
│     │  └─ VLM Checkbox
│     ├─ Processing Section (conditional)
│     │  ├─ ProcessingWidget
│     │  │  ├─ ProgressBar
│     │  │  └─ ResultPreview
│     │  └─ Reset Button
│     └─ Stats Section
│        └─ StatsWidget
│           └─ StatsCards (4 metrics + success rate)
└─ React Query Provider
```

### Backend Service Architecture

```
FastAPI App
├─ Middleware (CORS)
├─ Routes
│  └─ documents.py
│     ├─ upload_document()
│     ├─ get_processing_status()
│     ├─ download_result()
│     ├─ get_statistics()
│     ├─ get_supported_formats()
│     └─ delete_job()
├─ Services
│  ├─ DoclingService
│  │  ├─ get_converter()
│  │  ├─ process_document()
│  │  ├─ export_to_markdown()
│  │  └─ extract_tables()
│  ├─ ExportService
│  │  ├─ export_pdf_to_xlsx()
│  │  ├─ export_to_markdown_file()
│  │  ├─ determine_export_format()
│  │  └─ get_result_filename()
│  └─ JobManager
│     ├─ create_job()
│     ├─ get_job_status()
│     ├─ update_job_status()
│     ├─ process_document_job()
│     └─ get_all_stats()
├─ Utils
│  ├─ FileManager
│  ├─ Logger
│  └─ Constants
└─ Config (Settings)
```

## 💾 State Management

### Frontend State (React)

```typescript
// App Level
const [currentJobId, setCurrentJobId] = useState<string>();
const [completedJobs, setCompletedJobs] = useState<string[]>();

// Widget Level (React Query)
const { data: jobStatus } = useQuery({
  queryKey: ['job-status', jobId],
  queryFn: () => documentApi.getStatus(jobId),
  refetchInterval: 2000,  // Poll every 2s
});

const { data: stats } = useQuery({
  queryKey: ['stats'],
  queryFn: () => documentApi.getStats(),
  refetchInterval: 5000,  // Poll every 5s
});
```

### Backend State (In-Memory)

```python
# Global async-safe storage
_jobs_storage: dict[str, dict] = {}
_jobs_lock = asyncio.Lock()

# Async operations
@staticmethod
async def update_job_status(job_id: str, ...):
    async with _jobs_lock:
        _jobs_storage[job_id]["status"] = new_status
```

## 📈 Scalability Considerations

### Current Limitations
- **In-Memory Storage**: Теряется при перезагрузке сервера
- **Single Process**: Не масштабируется горизонтально
- **File System**: Ограничено локальным диском
- **Synchronous Docling**: Может заблокировать сервер

### Future Improvements
```
┌─────────────────────────────────────────┐
│ Add PostgreSQL/MongoDB for persistence  │
│ Implement job queue (Redis/RabbitMQ)    │
│ Add S3/Cloud storage for files          │
│ Use async Docling with worker pool      │
│ Implement load balancing (Nginx/k8s)    │
└─────────────────────────────────────────┘
```

## 🔐 Security Architecture

### Input Validation Layer
```python
# Request level
def validate_file_extension(filename: str) -> bool:
    # Check against ALLOWED_EXTENSIONS
    
# Request body validation with Pydantic
class UploadRequest(BaseModel):
    file: UploadFile
    enable_vlm: bool = False
```

### Error Handling
```python
try:
    # Process document
except ValueError:
    # Client error - send details
except Exception:
    # Server error - log internally, send generic message
```

### CORS Configuration
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
)
```

## 🚀 Performance Optimization

### Backend
- **Async I/O**: Non-blocking file operations
- **Background Tasks**: Processing not blocking response
- **Lazy Loading**: Docling converter loaded on first use
- **Caching**: In-memory job storage

### Frontend
- **React Query**: Automatic caching of API responses
- **Memoization**: Components re-render only when needed
- **Lazy Loading**: Code splitting with Vite
- **Progressive Enhancement**: Works without JS (partially)

## 🧪 Testing Architecture

### Backend Unit Tests
```
tests/
├─ test_docling_service.py
│  └─ Test document parsing
├─ test_export_service.py
│  └─ Test XLSX/MD export
└─ test_job_manager.py
   └─ Test job lifecycle
```

### Frontend Component Tests
```
src/__tests__/
├─ App.test.tsx
├─ UploadWidget.test.tsx
├─ ProcessingWidget.test.tsx
└─ StatsWidget.test.tsx
```

## 📋 Deployment Architecture

### Development
```
Local Machine
├─ Backend: python -m app.main (port 8000)
└─ Frontend: npm run dev (port 5173)
```

### Production (Docker)
```
Docker Container
├─ Backend: uvicorn app.main:app --host 0.0.0.0 --port 8000
└─ Frontend: (served by Nginx or built as static)
```

### Kubernetes (Future)
```
K8s Cluster
├─ Backend Pod(s) - Deployment
├─ Frontend Pod(s) - Deployment
├─ Redis Pod - StatefulSet (for caching)
├─ PostgreSQL Pod - StatefulSet (for persistence)
├─ Service - LoadBalancer
└─ Ingress - RoutingConfiguration
```

## 📚 Technology Stack Details

### Backend Stack
```
FastAPI
├─ Type hints & validation via Pydantic
├─ Auto-generated docs (Swagger/ReDoc)
├─ Built-in CORS support
└─ ASGI async support

Docling
├─ Document parsing
├─ OCR via pytesseract
├─ Table detection via ML
└─ Multiple output formats

Pandas
├─ DataFrame operations
├─ Excel export (openpyxl)
└─ Data manipulation

Uvicorn
├─ ASGI server
├─ Auto-reload in dev
└─ Production ready
```

### Frontend Stack
```
React
├─ Component-based UI
├─ Hooks for state management
├─ Fast rendering with VDOM

TypeScript
├─ Static type checking
├─ Better IDE support
├─ Compiler error prevention

Vite
├─ Fast dev server (esbuild)
├─ Optimized prod build
└─ Module federation ready

React Query
├─ Server state management
├─ Automatic caching
├─ Background refetching

Ant Design
├─ UI components library
├─ Responsive design
└─ Dark mode support
```

## 🔄 Extension Points

Где можно легко расширить функционал:

1. **Export Formats**: Добавить новые форматы в ExportService
2. **Document Types**: Поддержать новые типы документов
3. **Processing Pipeline**: Добавить шаги обработки в процесс
4. **UI Widgets**: Создавать новые компоненты на базе существующих
5. **Authentication**: Добавить авторизацию в FastAPI middleware
6. **Notifications**: Добавить WebSockets для real-time updates

---

**Архитектура спроектирована для простоты разработки и масштабируемости! 🎯**

