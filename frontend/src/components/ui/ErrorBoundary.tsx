import { Component } from 'react'
import type { ErrorInfo, ReactNode } from 'react'

interface State { error: Error | null }

export class ErrorBoundary extends Component<{ children: ReactNode; label?: string }, State> {
  state: State = { error: null }
  static getDerivedStateFromError(error: Error): State { return { error } }
  componentDidCatch(error: Error, info: ErrorInfo): void { console.error('UI error', error, info.componentStack) }
  render() {
    if (!this.state.error) return this.props.children
    return (
      <div className="state" role="alert" style={{ padding: 40 }}>
        <h2 style={{ color: 'var(--ink-900)' }}>Something went wrong{this.props.label ? ` in ${this.props.label}` : ''}</h2>
        <p>{this.state.error.message}</p>
        <button type="button" className="btn btn-secondary" onClick={() => this.setState({ error: null })}>Try again</button>
      </div>
    )
  }
}
