
import { useEffect, useState } from "react";
import {
  Activity, Bot, CheckCircle2, CircleAlert, Clock3, Command,
  History, LayoutDashboard, Loader2, Play, Settings,
  ShieldCheck, Sparkles, Terminal, Trash2, Globe, ArrowUpRight,
  XCircle, ChevronRight, Zap
} from "lucide-react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000";

const themes = [
  { id: "sky", name: "Sky Blue" },
  { id: "orange", name: "Soft Orange" },
  { id: "lavender", name: "Lavender" },
  { id: "sage", name: "Sage Green" },
  { id: "white", name: "Pure White" },
  { id: "midnight", name: "Midnight Forest" },
];

function getStoredHistory() {
  try {
    const saved = JSON.parse(
      localStorage.getItem("webtask-history") || "[]"
    );
    return Array.isArray(saved) ? saved.filter(Boolean) : [];
  } catch (error) {
    console.error("History loading error:", error);
    return [];
  }
}


function getStepSuccess(step) {
  if (step?.recovered === true) {
    return true;
  }

  if (!step || step.success === false || step.error) {
    return false;
  }

  if (
    step.result &&
    typeof step.result === "object" &&
    step.result.success === false
  ) {
    return false;
  }

  return true;
}


function formatValue(value) {
  if (value === null || value === undefined) {
    return "No additional details available.";
  }

  if (typeof value === "string") {
    return value;
  }

  try {
    return JSON.stringify(value, null, 2);
  } catch {
    return String(value);
  }
}

function App() {
  const [page, setPage] = useState("dashboard");

  const [theme, setTheme] = useState(() => {
    const saved = localStorage.getItem("webtask-theme");
    return themes.some((item) => item.id === saved)
      ? saved
      : "sage";
  });

  const [task, setTask] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const [history, setHistory] = useState(getStoredHistory);
  const [selectedHistory, setSelectedHistory] = useState(null);

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem("webtask-theme", theme);
  }, [theme]);

  useEffect(() => {
    try {
      localStorage.setItem(
        "webtask-history",
        JSON.stringify(history)
      );
    } catch (error) {
      console.error("History saving error:", error);
    }
  }, [history]);

  const steps = result?.steps || [];

  const successfulSteps = steps.filter(getStepSuccess).length;
  const failedSteps = steps.length - successfulSteps;

  const progress = steps.length
    ? Math.round((successfulSteps / steps.length) * 100)
    : 0;

  const runTask = async () => {
    if (!task.trim() || loading) return;

    const currentTask = task.trim();

    setLoading(true);
    setError("");
    setResult(null);
    setSelectedHistory(null);
    setPage("dashboard");

    try {
      const response = await fetch(`${API_URL}/run`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          task: currentTask,
        }),
      });

      let data;

      try {
        data = await response.json();
      } catch {
        throw new Error(
          "The backend returned an invalid response."
        );
      }

      if (!response.ok) {
        throw new Error(
          data.detail ||
          "The server could not complete the request."
        );
      }

      const responseSteps = Array.isArray(data.steps)
        ? data.steps
        : [];

      const hasFailedStep = responseSteps.some(
        (step) => !getStepSuccess(step)
      );

      const taskSucceeded =
        data.success === true && !hasFailedStep;

      const correctedData = {
        ...data,
        success: taskSucceeded,
        steps: responseSteps,
      };

      setResult(correctedData);

      const record = {
        id: Date.now(),
        task: currentTask,
        date: new Date().toLocaleString(),
        success: taskSucceeded,
        message: data.message || "No summary provided.",
        steps: responseSteps,
      };

      setHistory((previous) => [
        record,
        ...previous,
      ].slice(0, 50));

    } catch (err) {
      const message =
        err.message || "Something went wrong.";

      setError(message);

      setHistory((previous) => [
        {
          id: Date.now(),
          task: currentTask,
          date: new Date().toLocaleString(),
          success: false,
          message,
          steps: [],
        },
        ...previous,
      ].slice(0, 50));

    } finally {
      setLoading(false);
    }
  };

  const clearHistory = () => {
    if (window.confirm("Clear all saved task history?")) {
      setHistory([]);
      setSelectedHistory(null);
    }
  };

  const navigation = [
    {
      id: "dashboard",
      label: "Dashboard",
      icon: LayoutDashboard,
    },
    {
      id: "history",
      label: "History",
      icon: History,
    },
    {
      id: "settings",
      label: "Settings",
      icon: Settings,
    },
  ];

  return (
    <div className="app-shell">

      {/* SIDEBAR */}
      <aside className="sidebar">

        <div className="brand">
          <div className="brand-icon">
            <Bot size={25} />
          </div>

          <div>
            <h2>WebTask<span>AI</span></h2>
            <p>Browser automation</p>
          </div>
        </div>

        <div className="workspace-label">
          WORKSPACE
        </div>

        <nav className="nav-list">
          {navigation.map(({ id, label, icon: Icon }) => (
            <button
              key={id}
              className={`nav-item ${
                page === id ? "active" : ""
              }`}
              onClick={() => {
                setPage(id);
                setSelectedHistory(null);
              }}
            >
              <Icon size={18} />
              <span>{label}</span>

              {id === "history" && history.length > 0 && (
                <span className="nav-count">
                  {history.length}
                </span>
              )}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">

          <div className="security-card">
            <div className="security-icon">
              <ShieldCheck size={19} />
            </div>

            <strong>Safety first</strong>

            <p>
              Review important actions before final submission.
            </p>
          </div>

          <div className="profile">
            <div className="avatar">W</div>

            <div className="profile-text">
              <strong>WebTask AI</strong>
              <span>Local workspace</span>
            </div>

            <span className="online-dot" />
          </div>

        </div>
      </aside>

      {/* MAIN CONTENT */}
      <main className="main-content">

        <header className="topbar">
          <div className="breadcrumb">
            <span>Workspace</span>
            <ChevronRight size={15} />

            <strong>
              {navigation.find(
                (item) => item.id === page
              )?.label}
            </strong>
          </div>

          <div className="topbar-right">
            <span className="system-status">
              <span className="online-dot" />
              Local agent
            </span>

            <div className="top-avatar">
              <Bot size={18} />
            </div>
          </div>
        </header>

        {/* DASHBOARD */}
        {page === "dashboard" && (
          <section className="page-content">

            <div className="welcome-row">
              <div>
                <div className="eyebrow">
                  <Sparkles size={14} />
                  YOUR AI WORKSPACE
                </div>

                <h1>
                  Make the web work <span>for you.</span>
                </h1>

                <p>
                  Describe a task. Your AI agent will navigate,
                  interact and verify.
                </p>
              </div>

              <div className="date-chip">
                <Activity size={15} />
                Agent workspace
              </div>
            </div>

            {/* STATISTICS */}
            <div className="stats-grid">
              <Stat
                icon={Activity}
                label="Total tasks"
                value={history.length}
              />

              <Stat
                icon={CheckCircle2}
                label="Successful tasks"
                value={
                  history.filter((item) => item.success).length
                }
              />

              <Stat
                icon={Clock3}
                label="Latest activity"
                value={
                  history.length ? "Recorded" : "No activity"
                }
              />
            </div>

            {/* TASK INPUT */}
            <div className="task-card">

              <div className="section-heading">
                <div className="heading-icon">
                  <Command size={19} />
                </div>

                <div>
                  <h3>What should I do?</h3>
                  <p>
                    Give your browser agent a clear instruction.
                  </p>
                </div>

                <span className="ai-badge">
                  <Sparkles size={13} />
                  AI POWERED
                </span>
              </div>

              <textarea
                value={task}
                onChange={(event) =>
                  setTask(event.target.value)
                }
                onKeyDown={(event) => {
                  if (
                    event.key === "Enter" &&
                    (event.ctrlKey || event.metaKey)
                  ) {
                    runTask();
                  }
                }}
                placeholder="Example: Open the Selenium demo form and fill the text field with WebTask AI Test..."
                disabled={loading}
              />

              <div className="task-footer">
                <span>
                  <Globe size={14} />
                  Browser automation · Local AI
                </span>

                <button
                  className="run-button"
                  onClick={runTask}
                  disabled={loading || !task.trim()}
                >
                  {loading ? (
                    <Loader2
                      className="spin"
                      size={17}
                    />
                  ) : (
                    <Play
                      size={16}
                      fill="currentColor"
                    />
                  )}

                  {loading
                    ? "Running agent..."
                    : "Run task"}
                </button>
              </div>

              <div className="shortcut-hint">
                Tip: Press Ctrl + Enter to run
              </div>

            </div>

            {/* EXECUTION OVERVIEW */}
            <div className="section-title-row">
              <div>
                <h2>Execution overview</h2>
                <p>
                  Monitor your agent's latest activity.
                </p>
              </div>

              {loading && (
                <span className="running-label">
                  <span className="pulse-dot" />
                  Agent running
                </span>
              )}
            </div>

            <div className="overview-grid">

              {/* TIMELINE */}
              <div className="panel execution-panel">

                <div className="panel-header">
                  <div>
                    <h3>Execution timeline</h3>
                    <p>Step-by-step agent activity</p>
                  </div>

                  <span className="live-tag">
                    {loading ? "LIVE" : "ACTIVITY"}
                  </span>
                </div>

                {!loading && !result && !error && (
                  <EmptyState
                    icon={Terminal}
                    title="Ready when you are"
                    text="Run a task to see the agent's execution steps here."
                  />
                )}

                {loading && (
                  <div className="loading-state">
                    <Loader2
                      className="spin"
                      size={24}
                    />
                    <span>Agent is working...</span>
                  </div>
                )}

                {error && (
                  <div className="error-banner">
                    <XCircle size={17} />
                    {error}
                  </div>
                )}

                {steps.length > 0 && (
                  <div className="timeline">
                    {steps.map((step, index) => (
                      <TimelineStep
                        key={index}
                        step={step}
                        index={index}
                      />
                    ))}
                  </div>
                )}

                {result && (
                  <div
                    className={`result-banner ${
                      result.success
                        ? "success"
                        : "failure"
                    }`}
                  >
                    {result.success ? (
                      <CheckCircle2 size={18} />
                    ) : (
                      <CircleAlert size={18} />
                    )}

                    <div>
                      <strong>
                        {result.success
                          ? "Task completed"
                          : "Task needs attention"}
                      </strong>

                      <p>{formatValue(result.message)}</p>
                    </div>
                  </div>
                )}

              </div>

              {/* PROCESS ANALYTICS */}
              <div className="panel graph-panel">

                <div className="panel-header">
                  <div>
                    <h3>Process analytics</h3>
                    <p>
                      Latest execution breakdown
                    </p>
                  </div>

                  <Activity
                    size={18}
                    className="muted-icon"
                  />
                </div>

                <div className="graph-total">
                  <strong>{steps.length}</strong>
                  <span>Total steps</span>
                </div>

                <div className="bar-chart">

                  {steps.length > 0 ? (
                    steps.map((step, index) => {
                      const ok = getStepSuccess(step);

                      return (
                        <div
                          className="bar-column"
                          key={index}
                        >
                          <div className="bar-track">
                            <div
                              className={`bar-fill ${
                                ok
                                  ? "bar-success"
                                  : "bar-failed"
                              }`}
                              style={{ height: "100%" }}
                            />
                          </div>

                          <span>{index + 1}</span>
                        </div>
                      );
                    })
                  ) : (
                    <div className="empty-chart">
                      <Activity size={27} />
                      <span>
                        Your process graph will appear here
                      </span>
                    </div>
                  )}

                </div>

                <div className="chart-legend">
                  <span>
                    <i className="legend-dot green" />
                    Successful
                  </span>

                  <span>
                    <i className="legend-dot red" />
                    Failed
                  </span>
                </div>

                <div className="progress-block">
                  <div>
                    <span>Successful steps</span>
                    <strong>
                      {successfulSteps}/{steps.length}
                    </strong>
                  </div>

                  <div className="progress-track">
                    <div
                      style={{ width: `${progress}%` }}
                    />
                  </div>

                  <div>
                    <span>Failed steps</span>
                    <strong>{failedSteps}</strong>
                  </div>
                </div>

              </div>
            </div>

            {/* RECENT REQUESTS */}
            <div className="section-title-row recent-heading">
              <div>
                <h2>Recent requests</h2>
                <p>
                  Your latest browser automation tasks.
                </p>
              </div>

              <button
                className="text-button"
                onClick={() => setPage("history")}
              >
                View history
                <ArrowUpRight size={15} />
              </button>
            </div>

            <div className="recent-list">
              {history.slice(0, 3).map((item) => (
                <HistoryRow
                  key={item.id}
                  item={item}
                  onClick={() => {
                    setSelectedHistory(item);
                    setPage("history");
                  }}
                />
              ))}

              {history.length === 0 && (
                <div className="recent-empty">
                  Your previous requests will appear here.
                </div>
              )}
            </div>

          </section>
        )}

        {/* HISTORY PAGE */}
        {page === "history" && (
          <section className="page-content">

            <div className="welcome-row">
              <div>
                <div className="eyebrow">
                  <History size={14} />
                  ACTIVITY LOG
                </div>

                <h1>
                  Task <span>history.</span>
                </h1>

                <p>
                  Review your previous automation requests
                  and their results.
                </p>
              </div>

              <button
                className="clear-button"
                onClick={clearHistory}
                disabled={!history.length}
              >
                <Trash2 size={15} />
                Clear history
              </button>
            </div>

            {selectedHistory && (
              <div className="panel detail-panel">

                <div className="panel-header">
                  <div>
                    <h3>Request details</h3>
                    <p>{selectedHistory.date}</p>
                  </div>

                  <button
                    className="close-button"
                    onClick={() =>
                      setSelectedHistory(null)
                    }
                  >
                    Close
                  </button>
                </div>

                <h4>{selectedHistory.task}</h4>

                <p className="detail-message">
                  {formatValue(selectedHistory.message)}
                </p>

                {selectedHistory.steps?.map(
                  (step, index) => (
                    <TimelineStep
                      key={index}
                      step={step}
                      index={index}
                    />
                  )
                )}

              </div>
            )}

            <div className="panel history-panel">

              <div className="panel-header">
                <div>
                  <h3>All requests</h3>
                  <p>{history.length} saved tasks</p>
                </div>

                <History
                  size={19}
                  className="muted-icon"
                />
              </div>

              {history.length ? (
                history.map((item) => (
                  <HistoryRow
                    key={item.id}
                    item={item}
                    onClick={() =>
                      setSelectedHistory(item)
                    }
                  />
                ))
              ) : (
                <EmptyState
                  icon={History}
                  title="No history yet"
                  text="Your completed and failed requests will be saved here."
                />
              )}

            </div>
          </section>
        )}

        {/* SETTINGS PAGE */}
        {page === "settings" && (
          <section className="page-content">

            <div className="welcome-row">
              <div>
                <div className="eyebrow">
                  <Settings size={14} />
                  PREFERENCES
                </div>

                <h1>
                  Your <span>settings.</span>
                </h1>

                <p>
                  Personalize your WebTask AI workspace.
                </p>
              </div>
            </div>

            {/* THEMES */}
            <div className="panel settings-panel">

              <div className="panel-header">
                <div>
                  <h3>Appearance</h3>
                  <p>
                    Choose a theme for your workspace.
                  </p>
                </div>

                <Sparkles
                  size={19}
                  className="muted-icon"
                />
              </div>

              <div className="theme-grid">
                {themes.map((item) => (
                  <button
                    key={item.id}
                    className={`theme-option ${
                      theme === item.id ? "selected" : ""
                    }`}
                    onClick={() => setTheme(item.id)}
                    aria-pressed={theme === item.id}
                  >
                    <div
                      className={`theme-preview ${item.id}`}
                    >
                      <div className="preview-sidebar" />

                      <div className="preview-content">
                        <i />
                        <i />
                        <i />
                      </div>
                    </div>

                    <div className="theme-name">
                      <span>{item.name}</span>

                      {theme === item.id && (
                        <CheckCircle2 size={17} />
                      )}
                    </div>
                  </button>
                ))}
              </div>

            </div>

            {/* CONNECTION SETTINGS */}
            <div className="panel settings-panel">

              <div className="panel-header">
                <div>
                  <h3>Agent connection</h3>
                  <p>Local backend configuration.</p>
                </div>

                <Zap
                  size={19}
                  className="muted-icon"
                />
              </div>

              <div className="setting-row">
                <div>
                  <strong>FastAPI backend</strong>
                  <span>{API_URL}</span>
                </div>

                <span className="connection-label">
                  Local endpoint
                </span>
              </div>

              <div className="setting-row">
                <div>
                  <strong>Execution limit</strong>
                  <span>Maximum 14 browser tool calls</span>
                </div>

                <span className="connection-label">
                  Configured
                </span>
              </div>

              <div className="setting-row">
                <div>
                  <strong>History storage</strong>
                  <span>Saved in this browser</span>
                </div>

                <span className="connection-label">
                  Local
                </span>
              </div>

            </div>
          </section>
        )}

        <footer className="footer">
          <span>WebTask AI</span>
          <span>
            Built for smarter browser automation
          </span>
        </footer>

      </main>
    </div>
  );
}

/* STAT CARD */
function Stat({ icon: Icon, label, value }) {
  return (
    <div className="stat-card">
      <div className="stat-icon">
        <Icon size={18} />
      </div>

      <div>
        <span>{label}</span>
        <strong>{value}</strong>
      </div>
    </div>
  );
}

/* EMPTY STATE */
function EmptyState({ icon: Icon, title, text }) {
  return (
    <div className="empty-state">
      <div className="empty-icon">
        <Icon size={22} />
      </div>

      <strong>{title}</strong>
      <p>{text}</p>
    </div>
  );
}

/* EXECUTION TIMELINE */
function TimelineStep({ step, index }) {
  const [expanded, setExpanded] = useState(false);
  const ok = getStepSuccess(step);

  const tool = step.tool || step.name || "Browser action";
  const args = step.arguments || {};
  const result = step.result || {};

  const labels = {
    open_url: "Open website",
    observe_page: "Inspect webpage",
    click_element: "Click element",
    type_text: "Fill text field",
    select_option: "Select dropdown option",
    set_checked: "Change checkbox or radio",
  };

  const title = labels[tool] || tool;

  let description = "Browser action executed";

  if (tool === "open_url") {
    description =
      args.url || result.title || "Opening website";
  } else if (tool === "observe_page") {
    const fields = result.fields?.length ?? 0;
    const clickable = result.clickable?.length ?? 0;

    description =
      `Found ${fields} fields and ${clickable} clickable elements`;
  } else if (tool === "type_text") {
    description =
      `Entered "${args.value || ""}" in field ${args.index ?? ""}`;
  } else if (tool === "click_element") {
    description =
      `Clicked element ${args.index ?? ""}`;
  } else if (tool === "select_option") {
    description =
      `Selected "${args.value || ""}" in field ${args.index ?? ""}`;
  } else if (tool === "set_checked") {
    description =
      `${args.checked ? "Checked" : "Unchecked"} field ${args.index ?? ""}`;
  }

  const details = {
    tool,
    arguments: args,
    result,
  };

  return (
    <div
      className={`timeline-item ${
        expanded ? "expanded" : ""
      }`}
    >

      <div
        className={`timeline-marker ${
          ok ? "done" : "failed"
        }`}
      >
        {ok ? (
          <CheckCircle2 size={16} />
        ) : (
          <XCircle size={16} />
        )}
      </div>

      <div className="timeline-content">

        <button
          type="button"
          className="timeline-toggle"
          onClick={() =>
            setExpanded((previous) => !previous)
          }
          aria-expanded={expanded}
        >
          <div className="timeline-step-info">
            <div className="timeline-top">
              <strong>
                Step {index + 1} — {title}
              </strong>

              <span
                className={
                  ok ? "step-success" : "step-failed"
                }
              >
                {ok ? "Success" : "Failed"}
              </span>
            </div>

            <span className="timeline-description">
              {description}
            </span>
          </div>

          <ChevronRight
            size={18}
            className={`timeline-chevron ${
              expanded ? "rotated" : ""
            }`}
          />
        </button>

        {expanded && (
          <div className="timeline-expanded">

            <div className="details-heading">
              <Terminal size={14} />
              Execution details
            </div>

            <pre className="step-details">
              {JSON.stringify(details, null, 2)}
            </pre>

          </div>
        )}

      </div>
    </div>
  );
}

/* HISTORY ROW */
function HistoryRow({ item, onClick }) {
  return (
    <button
      className="history-row"
      onClick={onClick}
    >

      <div
        className={`history-status ${
          item.success ? "good" : "bad"
        }`}
      >
        {item.success ? (
          <CheckCircle2 size={17} />
        ) : (
          <XCircle size={17} />
        )}
      </div>

      <div className="history-info">
        <strong>{item.task}</strong>
        <span>{item.date}</span>
      </div>

      <span
        className={`history-result ${
          item.success ? "good-text" : "bad-text"
        }`}
      >
        {item.success ? "Completed" : "Failed"}
      </span>

      <ChevronRight
        size={17}
        className="muted-icon"
      />

    </button>
  );
}

export default App;
