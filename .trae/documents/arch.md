
# 独立的可视化全自动AI平台 - 技术架构文档

## 1. Architecture Design

```mermaid
graph TB
    subgraph "Frontend Layer"
        A[React App]
        B[React Router]
        C[Tailwind CSS]
        D[Zustand State]
        E[Lucide Icons]
    end
    
    subgraph "UI Components"
        F[Dashboard Components]
        G[Workflow Editor]
        H[Model Management]
        I[Task Monitoring]
        J[API Key Management]
    end
    
    subgraph "Data Layer"
        K[Local State]
        L[Mock API]
        M[Local Storage]
    end
    
    A --&gt; B
    A --&gt; C
    A --&gt; D
    A --&gt; E
    A --&gt; F
    A --&gt; G
    A --&gt; H
    A --&gt; I
    A --&gt; J
    D --&gt; K
    F --&gt; L
    G --&gt; L
    H --&gt; L
    I --&gt; L
    J --&gt; L
    L --&gt; M
```

## 2. Technology Description

- **Frontend**: React@19 + TypeScript + Tailwind CSS@4 + Vite@7
- **State Management**: Zustand
- **Routing**: React Router DOM@7
- **Icons**: Lucide React
- **UI Components**: Custom components with Tailwind CSS
- **Build Tool**: Vite
- **Initialization**: 基于现有 web 项目扩展

## 3. Route Definitions

| Route | Purpose |
|-------|---------|
| / | Dashboard 首页 |
| /workflows | 工作流列表 |
| /workflows/new | 新建工作流 |
| /workflows/:id | 工作流编辑器 |
| /models | 模型管理 |
| /tasks | 任务监控 |
| /api-keys | API密钥管理 |
| /settings | 设置页面 |

## 4. Data Model

### 4.1 Data Model Definition

```mermaid
erDiagram
    WORKFLOW {
        string id
        string name
        string description
        json nodes
        json connections
        boolean is_active
        datetime created_at
        datetime updated_at
    }
    
    NODE {
        string id
        string type
        string label
        json config
        number position_x
        number position_y
    }
    
    CONNECTION {
        string id
        string source_node
        string target_node
        string source_port
        string target_port
    }
    
    MODEL {
        string id
        string name
        string version
        string type
        string status
        json metrics
        datetime created_at
        datetime updated_at
    }
    
    TASK {
        string id
        string workflow_id
        string status
        json input
        json output
        string logs
        datetime started_at
        datetime completed_at
    }
    
    API_KEY {
        string id
        string name
        string key_hash
        string permissions
        datetime expires_at
        datetime created_at
        boolean is_active
    }
    
    WORKFLOW ||--o{ NODE : contains
    WORKFLOW ||--o{ CONNECTION : contains
    WORKFLOW ||--o{ TASK : triggers
    MODEL ||--o{ NODE : used_by
```

### 4.2 TypeScript Interfaces

```typescript
// Workflow Types
interface Workflow {
  id: string;
  name: string;
  description: string;
  nodes: Node[];
  connections: Connection[];
  isActive: boolean;
  createdAt: Date;
  updatedAt: Date;
}

interface Node {
  id: string;
  type: 'input' | 'process' | 'model' | 'output' | 'condition' | 'loop';
  label: string;
  config: Record&lt;string, any&gt;;
  positionX: number;
  positionY: number;
}

interface Connection {
  id: string;
  sourceNode: string;
  targetNode: string;
  sourcePort: string;
  targetPort: string;
}

// Model Types
interface Model {
  id: string;
  name: string;
  version: string;
  type: 'llm' | 'image' | 'audio' | 'custom';
  status: 'active' | 'inactive' | 'deploying';
  metrics: {
    accuracy?: number;
    latency?: number;
    throughput?: number;
    usage?: number;
  };
  createdAt: Date;
  updatedAt: Date;
}

// Task Types
interface Task {
  id: string;
  workflowId: string;
  status: 'pending' | 'running' | 'completed' | 'failed';
  input: Record&lt;string, any&gt;;
  output?: Record&lt;string, any&gt;;
  logs: string;
  startedAt?: Date;
  completedAt?: Date;
}

// API Key Types
interface ApiKey {
  id: string;
  name: string;
  keyPreview: string;
  permissions: string[];
  expiresAt?: Date;
  createdAt: Date;
  isActive: boolean;
}

// Dashboard Stats
interface DashboardStats {
  activeWorkflows: number;
  totalModels: number;
  completedTasks: number;
  totalRequests: number;
  averageLatency: number;
}

// Recent Activity
interface Activity {
  id: string;
  type: 'workflow' | 'model' | 'task';
  action: 'created' | 'updated' | 'deployed' | 'completed' | 'failed';
  title: string;
  timestamp: Date;
}
```

## 5. State Management (Zustand)

```typescript
import { create } from 'zustand';

interface AppState {
  // Workflows
  workflows: Workflow[];
  currentWorkflow: Workflow | null;
  setWorkflows: (workflows: Workflow[]) =&gt; void;
  setCurrentWorkflow: (workflow: Workflow | null) =&gt; void;
  addWorkflow: (workflow: Workflow) =&gt; void;
  updateWorkflow: (id: string, updates: Partial&lt;Workflow&gt;) =&gt; void;
  
  // Models
  models: Model[];
  setModels: (models: Model[]) =&gt; void;
  addModel: (model: Model) =&gt; void;
  
  // Tasks
  tasks: Task[];
  setTasks: (tasks: Task[]) =&gt; void;
  addTask: (task: Task) =&gt; void;
  updateTask: (id: string, updates: Partial&lt;Task&gt;) =&gt; void;
  
  // API Keys
  apiKeys: ApiKey[];
  setApiKeys: (keys: ApiKey[]) =&gt; void;
  addApiKey: (key: ApiKey) =&gt; void;
  
  // Dashboard
  stats: DashboardStats;
  activities: Activity[];
  setStats: (stats: DashboardStats) =&gt; void;
  setActivities: (activities: Activity[]) =&gt; void;
}

export const useAppStore = create&lt;AppState&gt;((set) =&gt; ({
  workflows: [],
  currentWorkflow: null,
  models: [],
  tasks: [],
  apiKeys: [],
  stats: {
    activeWorkflows: 0,
    totalModels: 0,
    completedTasks: 0,
    totalRequests: 0,
    averageLatency: 0,
  },
  activities: [],
  
  setWorkflows: (workflows) =&gt; set({ workflows }),
  setCurrentWorkflow: (currentWorkflow) =&gt; set({ currentWorkflow }),
  addWorkflow: (workflow) =&gt; set((state) =&gt; ({ 
    workflows: [...state.workflows, workflow] 
  })),
  updateWorkflow: (id, updates) =&gt; set((state) =&gt; ({
    workflows: state.workflows.map(w =&gt; 
      w.id === id ? { ...w, ...updates } : w
    )
  })),
  
  setModels: (models) =&gt; set({ models }),
  addModel: (model) =&gt; set((state) =&gt; ({ 
    models: [...state.models, model] 
  })),
  
  setTasks: (tasks) =&gt; set({ tasks }),
  addTask: (task) =&gt; set((state) =&gt; ({ 
    tasks: [...state.tasks, task] 
  })),
  updateTask: (id, updates) =&gt; set((state) =&gt; ({
    tasks: state.tasks.map(t =&gt; 
      t.id === id ? { ...t, ...updates } : t
    )
  })),
  
  setApiKeys: (apiKeys) =&gt; set({ apiKeys }),
  addApiKey: (apiKey) =&gt; set((state) =&gt; ({ 
    apiKeys: [...state.apiKeys, apiKey] 
  })),
  
  setStats: (stats) =&gt; set({ stats }),
  setActivities: (activities) =&gt; set({ activities }),
}));
```

## 6. Project Structure

```
/workspace/web/src/
├── components/
│   ├── ui/
│   │   ├── button.tsx
│   │   ├── card.tsx
│   │   ├── badge.tsx
│   │   ├── input.tsx
│   │   ├── select.tsx
│   │   ├── switch.tsx
│   │   └── ...
│   ├── layout/
│   │   ├── Sidebar.tsx
│   │   ├── Header.tsx
│   │   └── Layout.tsx
│   ├── dashboard/
│   │   ├── StatsCard.tsx
│   │   ├── QuickActions.tsx
│   │   └── ActivityTimeline.tsx
│   ├── workflow/
│   │   ├── NodePanel.tsx
│   │   ├── WorkflowCanvas.tsx
│   │   ├── Node.tsx
│   │   ├── Connection.tsx
│   │   └── ConfigPanel.tsx
│   ├── model/
│   │   ├── ModelCard.tsx
│   │   └── ModelDetail.tsx
│   └── task/
│       ├── TaskList.tsx
│       └── TaskDetail.tsx
├── pages/
│   ├── DashboardPage.tsx
│   ├── WorkflowsPage.tsx
│   ├── WorkflowEditorPage.tsx
│   ├── ModelsPage.tsx
│   ├── TasksPage.tsx
│   ├── ApiKeysPage.tsx
│   └── SettingsPage.tsx
├── hooks/
│   ├── useWorkflow.ts
│   ├── useDragDrop.ts
│   └── useWebSocket.ts
├── store/
│   └── index.ts (zustand store)
├── types/
│   └── index.ts
├── utils/
│   ├── mockData.ts
│   └── helpers.ts
├── App.tsx
├── main.tsx
└── index.css
```
