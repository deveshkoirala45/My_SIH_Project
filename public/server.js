const express = require('express');
const { spawn } = require('child_process');
const path = require('path');
const app = express();

// ==================== CONFIG ====================
const PORT = process.env.PORT || 3000;
const isProduction = process.env.NODE_ENV === 'production';

// Serve static files (HTML, CSS, JS, images)
app.use(express.static(path.join(__dirname, 'public')));

// Optional: Simple in-memory cache to avoid spamming Python
const cache = new Map();
const CACHE_TTL = 5 * 60 * 1000; // 5 minutes

function getCacheKey(train, current, delay, variant = 'main') {
  return `${train}|${current}|${delay}|${variant}`;
}

// ==================== HELPERS ====================
function runPython(scriptArgs, timeoutMs = 30000) {
  return new Promise((resolve, reject) => {
    const scriptPath = path.join(__dirname, 'route_optimizer.py');
    const py = spawn('python3', [scriptPath, ...scriptArgs]);

    let output = '';01
    let error = '';

    py.stdout.on('data', (data) => { output += data.toString(); });
    py.stderr.on('data', (data) => { error += data.toString(); });

    const timer = setTimeout(() => {
      py.kill('SIGKILL');
      reject(new Error('Python script timed out (30s)'));
    }, timeoutMs);

    py.on('close', (code) => {
      clearTimeout(timer);
      if (code !== 0) {
        console.error('Python error:', error);
        return reject(new Error(`Python exited with code ${code}`));
      }
      try {
        const parsed = JSON.parse(output.trim());
        resolve(parsed);
      } catch (e) {
        console.error('Invalid JSON from Python:', output);
        reject(new Error('Failed to parse Python output'));
      }
    });
  });
}

// ==================== ROUTES ====================

// 1. Get list of stations for dropdown
app.get('/api/stations', async (req, res) => {
  const { train } = req.query;
  if (!train) return res.status(400).json({ error: 'train parameter required' });

  try {
    const stations = await runPython(['--stations', train]);
    res.json(stations);
  } catch (err) {
    // Fallback hardcoded (in case Python fails)
    const fallbacks = {
      '12488': ['ANVT','GZB','ALJN','TDL','CNB','PRYJ','MZP','DDU','DLN','DNR','PPTA','BJU','BGS','KGG','NNA','KIR','PRNA','ARQ','FBG','JBN'],
      '12487': ['JBN','FBG','ARQ','PRNA','KIR','NNA','KGG','BGS','BJU','PPTA','DNR','DLN','DDU','MZP','PRYJ','CNB','TDL','ALJN','GZB','ANVT'],
      '12137': ['CSMT','DR','KYN','KSRA','NS','MMR','CSN','JL','BSL','BAU','KNW','KIQ','HD','BPF','ET','RKMP','BPL','BHS','GAB','BINA','LAR','VGLJ','DAA','DBA','GWL','MRA','DHO','AGC','RKM','MTJ','KKDE','FDB','NZM','NDLS','DKZ','SSB','BGZ','ROK','JIND','NRW','TNA','JHL','BRT','BLZ','MSW','MUR','BTI','GNA','GJS','KKP','FDK','FZR'],
      '12138': ['FZR','FDK','KKP','GJS','GNA','BTI','MUR','MSW','BLZ','BRT','JHL','TNA','NRW','JIND','ROK','BGZ','SSB','DKZ','NDLS','FDB','KKDE','MTJ','RKM','AGC','DHO','MRA','GWL','DBA','DAA','VGLJ','LAR','BINA','GAB','BHS','BPL','RKMP','ET','BPF','HD','KIQ','KNW','BAU','BSL','JL','CSN','MMR','NS','KYN','DR','CSMT'],
    };
    res.json(fallbacks[train] || []);
  }
});

// 2. Load main route (used when page first loads)
app.get('/api/route', async (req, res) => {
  const { train, date } = req.query;
  if (!train) return res.status(400).json({ error: 'train required' });

  // Assume starting from first station with 0 delay
  const firstStation = {
    '12488': 'ANVT',
    '12487': 'JBN',
    '12137': 'CSMT',
    '12138': 'FZR'
  }[train] || 'ANVT';

  try {
    const result = await runPython([train, firstStation, '0']);
    result.name = train.includes('1248') ? 'Seemanchal Express' : 'Punjab Mail';
    result.delay = 0;
    res.json(result);
  } catch (err) {
    console.error('Route load failed:', err.message);
    res.status(500).json({ error: 'Failed to load route' });
  }
});

// 3. AI Reroute (main endpoint)
app.get('/api/reroute', async (req, res) => {
  const { train, current, delay = '0', variant = 'main' } = req.query;

  if (!train || !current) {
    return res.status(400).json({ error: 'train and current station required' });
  }

  const cacheKey = getCacheKey(train, current, delay, variant);
  const cached = cache.get(cacheKey);
  if (cached && Date.now() - cached.timestamp < CACHE_TTL) {
    return res.json(cached.data);
  }

  try {
    const result = await runPython([train, current, delay]);
    result.name = train.includes('1248') ? 'Seemanchal Express' : 'Punjab Mail';

    // Cache result
    cache.set(cacheKey, { data: result, timestamp: Date.now() });
    if (cache.size > 500) cache.clear(); // prevent memory leak

    res.json(result);
  } catch (err) {
    console.error('Reroute failed:', err.message);
    res.status(500).json({ error: 'A* rerouting failed — check server logs' });
  }
});

// 4. SPA fallback — always serve index.html
app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// ==================== START SERVER ====================
app.listen(PORT, () => {
  console.log(`LocoLogic AI Pro running at http://localhost:${PORT}`);
  console.log(`Mode: ${isProduction ? 'Production' : 'Development'}`);
});