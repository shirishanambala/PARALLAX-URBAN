import { useState, useEffect } from 'react';
import './Prediction.css';

interface PredictionResponse {
  success: boolean;
  model: string;
  model_type: string;
  target_date: string;
  prediction_mm: number;
  units: string;
  timestamp: string;
  data_provenance: {
    source: string;
    data_file: string;
    coordinate_offset: string;
  };
  limitations: string[];
  error?: string;
  input_date?: string;
  input_rainfall_mm?: number;
  window_days?: number;
  average_rainfall_mm?: number;
  input_date_range?: {
    start: string;
    end: string;
  };
}

interface ConcernResponse {
  success: boolean;
  model: string;
  model_type: string;
  concern_level: string;
  concern_description: string;
  rainfall_mm: number;
  thresholds: {
    HIGH: number;
    MEDIUM: number;
    LOW: number;
  };
  units: string;
  timestamp: string;
  limitations: string[];
  disclaimer: string;
}

interface EvaluationResponse {
  success: boolean;
  model: string;
  evaluation_period: {
    start: string;
    end: string;
    test_days: number;
  };
  metrics: {
    mae_mm: number;
    rmse_mm: number;
    mean_actual_mm: number;
    mean_predicted_mm: number;
  };
  interpretation: {
    mae: string;
    rmse: string;
  };
  timestamp: string;
  error?: string;
}

const Prediction = () => {
  const [activeTab, setActiveTab] = useState<'persistence' | 'moving-average' | 'concern' | 'evaluation'>('persistence');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  
  // Prediction states
  const [persistenceResult, setPersistenceResult] = useState<PredictionResponse | null>(null);
  const [movingAvgResult, setMovingAvgResult] = useState<PredictionResponse | null>(null);
  const [concernResult, setConcernResult] = useState<ConcernResponse | null>(null);
  const [rainfallInput, setRainfallInput] = useState<number>(0);
  const [windowDays, setWindowDays] = useState<number>(7);
  
  // Evaluation states
  const [persistenceEval, setPersistenceEval] = useState<EvaluationResponse | null>(null);
  const [movingAvgEval, setMovingAvgEval] = useState<EvaluationResponse | null>(null);

  const API_BASE = 'http://127.0.0.1:8000';

  useEffect(() => {
    loadPersistencePrediction();
    loadEvaluation();
  }, []);

  const loadPersistencePrediction = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch(`${API_BASE}/api/prediction/rainfall/persistence`);
      const data = await response.json();
      setPersistenceResult(data);
    } catch (err) {
      setError('Failed to load persistence prediction');
    } finally {
      setLoading(false);
    }
  };

  const loadMovingAveragePrediction = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch(`${API_BASE}/api/prediction/rainfall/moving-average?window_days=${windowDays}`);
      const data = await response.json();
      setMovingAvgResult(data);
    } catch (err) {
      setError('Failed to load moving average prediction');
    } finally {
      setLoading(false);
    }
  };

  const loadConcernIndicator = async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await fetch(`${API_BASE}/api/prediction/rainfall/concern?rainfall_mm=${rainfallInput}`);
      const data = await response.json();
      setConcernResult(data);
    } catch (err) {
      setError('Failed to load concern indicator');
    } finally {
      setLoading(false);
    }
  };

  const loadEvaluation = async () => {
    setLoading(true);
    setError(null);
    try {
      const [persistenceRes, movingAvgRes] = await Promise.all([
        fetch(`${API_BASE}/api/prediction/evaluation/persistence`),
        fetch(`${API_BASE}/api/prediction/evaluation/moving-average?window_days=${windowDays}`)
      ]);
      
      const persistenceData = await persistenceRes.json();
      const movingAvgData = await movingAvgRes.json();
      
      setPersistenceEval(persistenceData);
      setMovingAvgEval(movingAvgData);
    } catch (err) {
      setError('Failed to load evaluation metrics');
    } finally {
      setLoading(false);
    }
  };

  const getConcernBadgeClass = (level: string) => {
    switch (level) {
      case 'HIGH': return 'badge high';
      case 'MEDIUM': return 'badge medium';
      case 'LOW': return 'badge low';
      default: return 'badge none';
    }
  };

  return (
    <div className="prediction">
      <div className="prediction-header">
        <h1>Rainfall Prediction</h1>
        <p className="subtitle">Phase 6B: Statistical Baseline Models</p>
      </div>

      <div className="tabs">
        <button 
          className={activeTab === 'persistence' ? 'active' : ''} 
          onClick={() => setActiveTab('persistence')}
        >
          Persistence Baseline
        </button>
        <button 
          className={activeTab === 'moving-average' ? 'active' : ''} 
          onClick={() => setActiveTab('moving-average')}
        >
          Moving Average
        </button>
        <button 
          className={activeTab === 'concern' ? 'active' : ''} 
          onClick={() => setActiveTab('concern')}
        >
          Flood Concern
        </button>
        <button 
          className={activeTab === 'evaluation' ? 'active' : ''} 
          onClick={() => setActiveTab('evaluation')}
        >
          Model Evaluation
        </button>
      </div>

      {error && <div className="error">{error}</div>}

      {activeTab === 'persistence' && (
        <div className="tab-content">
          <h2>Persistence Baseline</h2>
          <p className="description">Tomorrow's rainfall = today's rainfall</p>
          
          {loading ? (
            <div className="loading">Loading...</div>
          ) : persistenceResult ? (
            <div className="result-card">
              {persistenceResult.success ? (
                <>
                  <div className="metric">
                    <label>Predicted Rainfall</label>
                    <span className="value">{persistenceResult.prediction_mm.toFixed(2)} mm</span>
                  </div>
                  <div className="metric">
                    <label>Target Date</label>
                    <span className="value">{persistenceResult.target_date}</span>
                  </div>
                  {persistenceResult.input_date && (
                    <div className="metric">
                      <label>Input Date</label>
                      <span className="value">{persistenceResult.input_date}</span>
                    </div>
                  )}
                  <div className="limitations">
                    <h3>Limitations</h3>
                    <ul>
                      {persistenceResult.limitations.map((limit, i) => (
                        <li key={i}>{limit}</li>
                      ))}
                    </ul>
                  </div>
                  <div className="provenance">
                    <h3>Data Provenance</h3>
                    <p><strong>Source:</strong> {persistenceResult.data_provenance.source}</p>
                    <p><strong>Coordinate Offset:</strong> {persistenceResult.data_provenance.coordinate_offset}</p>
                  </div>
                </>
              ) : (
                <div className="error">{persistenceResult.error}</div>
              )}
            </div>
          ) : null}
          
          <button className="refresh-btn" onClick={loadPersistencePrediction}>Refresh</button>
        </div>
      )}

      {activeTab === 'moving-average' && (
        <div className="tab-content">
          <h2>Moving Average Prediction</h2>
          <p className="description">Tomorrow's rainfall = N-day moving average</p>
          
          <div className="input-group">
            <label>Window Days:</label>
            <input 
              type="number" 
              min="1" 
              max="30" 
              value={windowDays} 
              onChange={(e) => setWindowDays(parseInt(e.target.value))}
            />
            <button onClick={loadMovingAveragePrediction}>Update</button>
          </div>
          
          {loading ? (
            <div className="loading">Loading...</div>
          ) : movingAvgResult ? (
            <div className="result-card">
              {movingAvgResult.success ? (
                <>
                  <div className="metric">
                    <label>Predicted Rainfall</label>
                    <span className="value">{movingAvgResult.prediction_mm.toFixed(2)} mm</span>
                  </div>
                  <div className="metric">
                    <label>Target Date</label>
                    <span className="value">{movingAvgResult.target_date}</span>
                  </div>
                  {movingAvgResult.window_days !== undefined && (
                    <div className="metric">
                      <label>Window Days</label>
                      <span className="value">{movingAvgResult.window_days}</span>
                    </div>
                  )}
                  {movingAvgResult.average_rainfall_mm !== undefined && (
                    <div className="metric">
                      <label>Average Rainfall</label>
                      <span className="value">{movingAvgResult.average_rainfall_mm.toFixed(2)} mm</span>
                    </div>
                  )}
                  <div className="limitations">
                    <h3>Limitations</h3>
                    <ul>
                      {movingAvgResult.limitations.map((limit, i) => (
                        <li key={i}>{limit}</li>
                      ))}
                    </ul>
                  </div>
                  <div className="provenance">
                    <h3>Data Provenance</h3>
                    <p><strong>Source:</strong> {movingAvgResult.data_provenance.source}</p>
                    <p><strong>Coordinate Offset:</strong> {movingAvgResult.data_provenance.coordinate_offset}</p>
                  </div>
                </>
              ) : (
                <div className="error">{movingAvgResult.error}</div>
              )}
            </div>
          ) : null}
        </div>
      )}

      {activeTab === 'concern' && (
        <div className="tab-content">
          <h2>Flood Concern Indicator</h2>
          <p className="warning">This is a rainfall concern indicator, NOT a flood prediction.</p>
          
          <div className="input-group">
            <label>Rainfall (mm):</label>
            <input 
              type="number" 
              min="0" 
              step="0.1" 
              value={rainfallInput} 
              onChange={(e) => setRainfallInput(parseFloat(e.target.value))}
            />
            <button onClick={loadConcernIndicator}>Check Concern</button>
          </div>
          
          {loading ? (
            <div className="loading">Loading...</div>
          ) : concernResult ? (
            <div className="result-card">
              {concernResult.success ? (
                <>
                  <div className="metric">
                    <label>Concern Level</label>
                    <span className={`value ${getConcernBadgeClass(concernResult.concern_level)}`}>
                      {concernResult.concern_level}
                    </span>
                  </div>
                  <div className="metric">
                    <label>Description</label>
                    <span className="value">{concernResult.concern_description}</span>
                  </div>
                  <div className="metric">
                    <label>Rainfall</label>
                    <span className="value">{concernResult.rainfall_mm} mm</span>
                  </div>
                  <div className="thresholds">
                    <h3>Thresholds</h3>
                    <ul>
                      <li>HIGH: {concernResult.thresholds.HIGH} mm</li>
                      <li>MEDIUM: {concernResult.thresholds.MEDIUM} mm</li>
                      <li>LOW: {concernResult.thresholds.LOW} mm</li>
                    </ul>
                  </div>
                  <div className="limitations">
                    <h3>Limitations</h3>
                    <ul>
                      {concernResult.limitations.map((limit, i) => (
                        <li key={i}>{limit}</li>
                      ))}
                    </ul>
                  </div>
                  <div className="disclaimer">
                    <strong>Disclaimer:</strong> {concernResult.disclaimer}
                  </div>
                </>
              ) : (
                <div className="error">Failed to load concern indicator</div>
              )}
            </div>
          ) : null}
        </div>
      )}

      {activeTab === 'evaluation' && (
        <div className="tab-content">
          <h2>Model Evaluation</h2>
          <p className="description">Performance metrics on test set (2024)</p>
          
          {loading ? (
            <div className="loading">Loading...</div>
          ) : persistenceEval && movingAvgEval ? (
            <div className="evaluation-cards">
              <div className="eval-card">
                <h3>Persistence Baseline</h3>
                {persistenceEval.success ? (
                  <>
                    <div className="metric">
                      <label>MAE</label>
                      <span className="value">{persistenceEval.metrics.mae_mm.toFixed(3)} mm</span>
                    </div>
                    <div className="metric">
                      <label>RMSE</label>
                      <span className="value">{persistenceEval.metrics.rmse_mm.toFixed(3)} mm</span>
                    </div>
                    <div className="metric">
                      <label>Test Period</label>
                      <span className="value">{persistenceEval.evaluation_period.start} to {persistenceEval.evaluation_period.end}</span>
                    </div>
                    <div className="metric">
                      <label>Test Days</label>
                      <span className="value">{persistenceEval.evaluation_period.test_days}</span>
                    </div>
                    <div className="interpretation">
                      <p>{persistenceEval.interpretation.mae}</p>
                      <p>{persistenceEval.interpretation.rmse}</p>
                    </div>
                  </>
                ) : (
                  <div className="error">{persistenceEval.error}</div>
                )}
              </div>
              
              <div className="eval-card">
                <h3>Moving Average ({windowDays}-day)</h3>
                {movingAvgEval.success ? (
                  <>
                    <div className="metric">
                      <label>MAE</label>
                      <span className="value">{movingAvgEval.metrics.mae_mm.toFixed(3)} mm</span>
                    </div>
                    <div className="metric">
                      <label>RMSE</label>
                      <span className="value">{movingAvgEval.metrics.rmse_mm.toFixed(3)} mm</span>
                    </div>
                    <div className="metric">
                      <label>Test Period</label>
                      <span className="value">{movingAvgEval.evaluation_period.start} to {movingAvgEval.evaluation_period.end}</span>
                    </div>
                    <div className="metric">
                      <label>Test Days</label>
                      <span className="value">{movingAvgEval.evaluation_period.test_days}</span>
                    </div>
                    <div className="interpretation">
                      <p>{movingAvgEval.interpretation.mae}</p>
                      <p>{movingAvgEval.interpretation.rmse}</p>
                    </div>
                  </>
                ) : (
                  <div className="error">{movingAvgEval.error}</div>
                )}
              </div>
            </div>
          ) : null}
          
          <button className="refresh-btn" onClick={loadEvaluation}>Refresh Evaluation</button>
        </div>
      )}
    </div>
  );
};

export default Prediction;
