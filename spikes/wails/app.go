package main

import (
	"context"
	"fmt"
	"os"
	"sync"
	"time"
)

// App is the Wails backend. It exists only to answer the spike questions:
// how long until the UI is up, and did a button click actually land.
type App struct {
	ctx   context.Context
	start time.Time
	mu    sync.Mutex
}

func NewApp() *App {
	return &App{start: time.Now()}
}

func (a *App) startup(ctx context.Context) {
	a.ctx = ctx
}

// UptimeMS is process start -> now, used to measure time to first window.
func (a *App) UptimeMS() int64 {
	return time.Since(a.start).Milliseconds()
}

func (a *App) logEvent(kind, value string) string {
	a.mu.Lock()
	defer a.mu.Unlock()
	f, err := os.OpenFile("spikes.log", os.O_CREATE|os.O_APPEND|os.O_WRONLY, 0644)
	if err != nil {
		return "log error: " + err.Error()
	}
	defer f.Close()
	if _, err := fmt.Fprintf(f, "%s uptime=%dms %s=%s\n",
		time.Now().Format(time.RFC3339), time.Since(a.start).Milliseconds(), kind, value); err != nil {
		return "log error: " + err.Error()
	}
	return "ok"
}

// Metric records one measurement from the frontend.
func (a *App) Metric(name, value string) string {
	return a.logEvent("metric", name+"="+value)
}

// Click records a button click with the letter and the uptime at that moment.
func (a *App) Click(letter string) string {
	return a.logEvent("click", "letter="+letter)
}
