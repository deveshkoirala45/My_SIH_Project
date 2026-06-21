// script.js - Extracted and commented JavaScript for clarity and maintainability

// API Key - Replace with your actual key from indianrailapi.com
const API_KEY = 'YOUR_API_KEY_HERE';

// Global variables for map and UI elements
let map, routeLayer, trainMarker, stopMarkers = [], currentTrain = null, currentDirection = "Onward";

// Custom train icon for markers
const trainIcon = L.icon({
  iconUrl: 'https://img.icons8.com/fluency/80/train.png',
  iconSize: [60, 60],
  iconAnchor: [30, 30],
  popupAnchor: [0, -30]
});

// Train data object - Contains routes, stations, and alternative paths for each train
const trains = {
  "12137": { 
    name: "12137 Punjab Mail (Onward)", returnNo: "12138", returnName: "12138 Punjab Mail (Return)", 
    coords: [[18.940,72.835],[19.0186,72.8435],[19.228,73.140],[19.827,73.668],[20.150,73.503],[20.844,73.708],[21.450,74.025],[21.153,75.062],[21.146,75.960],[22.107,76.472],[22.335,77.093],[22.720,77.468],[22.964,77.569],[23.231,77.436],[23.766,77.737],[24.172,77.919],[25.221,78.470],[25.490,78.200],[25.870,78.331],[26.212,78.177],[26.903,78.027],[27.393,77.698],[28.583,77.313],[28.704,77.102],[28.895,76.610],[29.148,76.299],[29.685,76.990],[29.969,76.837],[30.378,76.453],[30.701,76.221],[31.147,75.798],[31.701,75.141],[31.818,74.808],[31.319,74.452]],
    stations: ["CSMT Mumbai","DR Dadar","KYN Kalyan","KSRA Kasara","NK Nashik Road","MMR Manmad","CSMT Chalisgaon","JL Jalgaon","BSL Bhusaval","BAU Burhanpur","KTE Khandwa","KIKA Khirkiya","HBD Harda","BPL Bhopal","VID Vidisha","BAQ Ganj Basoda","BINA Bina","LAR Lalitpur","BAB Babina","VGLJ Jhansi","DAA Datia","DBA Dabra","GWL Gwalior","MOZ Morena","DHO Dholpur","AGC Agra Cantt","RKM Raja Ki Mandi","MTJ Mathura","FDB Faridabad","NZM Hazrat Nizamuddin","NDLS New Delhi","DKZ Delhi Kishanganj","SSB Shakurbasti","BGZ Bahadurgarh","ROK Rohtak","JIND Jind","NRW Narwana","JHL Jakhal","BTI Bathinda","FZR Firozpur"],
    normalPath: "CSMT → DR → KYN → KSRA → NK → MMR → CSMT → JL → BSL → BAU → KTE → KIKA → HBD → BPL → VID → BAQ → BINA → LAR → BAB → VGLJ → DAA → DBA → GWL → MOZ → DHO → AGC → RKM → MTJ → FDB → NZM → NDLS → DKZ → SSB → BGZ → ROK → JIND → NRW → JHL → BTI → FZR",
    altPaths: {1: ["punjab1.html", "+95 min"], 2: ["punjab2.html", "+130 min"], 3: ["punjab3.html", "+165 min Best"] }
  },
  "12370": { 
    name: "12370 Kumbh Express (Onward)", returnNo: "12369", returnName: "12369 Kumbh Express (Return)", 
    coords: [[30.316,78.032],[29.945,78.164],[29.749,78.019],[28.980,77.707],[28.383,77.304],[27.175,78.008],[26.847,80.946],[26.231,81.234],[25.435,81.846],[25.317,82.921],[25.158,83.680],[25.103,85.373],[25.221,85.986],[25.379,86.473],[25.558,86.149],[25.881,86.596],[25.870,87.635],[25.565,88.192],[22.573,88.364]],
    stations: ["DDN Dehradun","HW Haridwar","LRJ Laksar","MB Moradabad","BE Bareilly","SPN Shahjahanpur","LKO Lucknow","SLN Sultanpur","BSB Varanasi","MZP Mirzapur","DDU Pt. Deen Dayal Upadhyaya","DLN Dildarnagar","BXR Buxar","ARA Ara","DNR Danapur","PNBE Patna","MKA Mokama","KIUL Kiul","JMU Jamui","JAJ Jhajha","JSME Jasidih","MDP Madhupur","CRJ Chittaranjan","ASN Asansol","HWH Howrah"],
    normalPath: "DDN → HW → LRJ → MB → BE → SPN → LKO → SLN → BSB → MZP → DDU → DLN → BXR → ARA → DNR → PNBE → MKA → KIUL → JMU → JAJ → JSME → MDP → CRJ → ASN → HWH",
    altPaths: {1: ["kumbh1.html", "+110 min Best"], 2: ["kumbh2.html", "+175 min Spiritual"], 3: ["kumbh3.html", "+245 min"] }
  },
  "12488": { 
    name: "12488 Seemanchal Express (Onward)", returnNo: "12487", returnName: "12487 Seemanchal Express (Return)", 
    coords: [[28.662,77.313],[28.669,77.449],[27.889,78.074],[27.502,78.240],[26.450,80.331],[25.435,81.846],[25.317,82.921],[25.158,83.680],[25.103,85.373],[25.603,85.137],[25.881,86.596],[25.558,86.149],[25.870,87.635],[25.565,88.192],[25.221,85.986],[26.400,87.970]],
    stations: ["ANVT Anand Vihar","GZB Ghaziabad","ALJN Aligarh","TDL Tundla","CNB Kanpur Central","PRYJ Prayagraj","MZP Mirzapur","DDU Pt. Deen Dayal Upadhyaya","DLN Dildarnagar","BXR Buxar","ARA Ara","DNR Danapur","PNBE Patna","MKA Mokama","BGS Begusarai","KGG Khagaria","NNA Naugachhia","KIR Katihar","PRNA Purnea","ARQ Arariya Court","FBG Forbesganj","JBN Jogbani"],
    normalPath: "ANVT → GZB → ALJN → TDL → CNB → PRYJ → MZP → DDU → DLN → BXR → ARA → DNR → PNBE → MKA → BGS → KGG → NNA → KIR → PRNA → ARQ → FBG → JBN",
    altPaths: {1: ["seemanchal1.html", "+72 min"], 2: ["seemanchal2.html", "+90 min"], 3: ["seemanchal3.html", "+68 min Best"] }
  },
  "12555": { 
    name: "12555 Gorakhdham SF Express (Onward)", returnNo: "12556", returnName: "12556 Gorakhdham SF Express (Return)", 
    coords: [[26.761,83.373],[26.449,83.231],[26.233,82.727],[26.028,82.559],[25.810,82.263],[25.317,82.921],[25.435,81.846],[26.231,81.234],[26.847,80.946],[27.175,80.098],[28.583,77.313],[28.704,77.102],[28.895,76.610],[29.148,76.299],[29.537,75.026],[29.988,75.379],[30.210,74.945]],
    stations: ["GKP Gorakhpur","KLD Khalilabad","BST Basti","BV Babhnan","MUR Mankapur","GD Gonda","BBK Barabanki","LKO Lucknow","ON Unnao","CNB Kanpur Central","NDLS New Delhi","SSB Shakurbasti","NNO Nangloi","BGZ Bahadurgarh","ROK Rohtak","KLNK Kalanaur Kalan","BNW Bhiwani","HSR Hisar","BHT Bhattu","SSA Sirsa","BTI Bathinda"],
    normalPath: "GKP → KLD → BST → BV → MUR → GD → BBK → LKO → ON → CNB → NDLS → SSB → NNO → BGZ → ROK → KLNK → BNW → HSR → BHT → SSA → BTI",
    altPaths: {1: ["gorakhdham1.html", "+0 min"], 2: ["gorakhdham2.html", "+45 min"], 3: ["gorakhdham3.html", "+120 min Best"] }
  },
  "14731": { 
    name: "14731 Kisan Express (Onward)", returnNo: "14732", returnName: "14732 Kisan Express (Return)", 
    coords: [[28.614,77.209],[28.660,77.227],[28.891,76.579],[29.148,76.299],[29.318,75.976],[29.537,75.026],[29.988,75.379],[30.210,74.945]],
    stations: ["DLI Old Delhi","DKZ Delhi Kishanganj","SSB Shakurbasti","NNO Nangloi","BGZ Bahadurgarh","SPZ Sampla","ROK Rohtak","KLNK Kalanaur Kalan","BNW Bhiwani","HSR Hisar","BHT Bhattu","SSA Sirsa","BTI Bathinda"],
    normalPath: "DLI → DKZ → SSB → NNO → BGZ → SPZ → ROK → KLNK → BNW → HSR → BHT → SSA → BTI",
    altPaths: {1: ["kisan1.html", "+55 min"], 2: ["kisan2.html", "+92 min Best"] }
  },
  "14609": { 
    name: "14609 Hemkunt Express (Onward)", returnNo: "14610", returnName: "14610 Hemkunt Express (Return)", 
    coords: [[30.0869,78.2676],[29.9457,78.1642],[29.749,78.019],[29.612,78.343],[29.967,77.545],[30.3782,76.7767],[30.703,76.822],[30.900,75.857],[31.326,75.346],[31.701,75.141],[32.265,75.642],[32.706,74.879],[32.989,74.932]],
    stations: ["YNRK Rishikesh","HW Haridwar","LRJ Laksar","NBD Najibabad","SRE Saharanpur","UMB Ambala","CDG Chandigarh","LDH Ludhiana","JRC Jalandhar Cant","PHR Phillaur","PGW Phagwara","PTKC Pathankot Cantt","JAT Jammu Tawi","SVDK Shri Mata Vaishno Devi Katra"],
    normalPath: "YNRK → HW → LRJ → NBD → SRE → UMB → CDG → LDH → JRC → PHR → PGW → PTKC → JAT → SVDK",
    altPaths: {1: ["hemkunt1.html", "+80 min"], 2: ["hemkunt2.html", "+120 min"], 3: ["hemkunt3.html", "+150 min Best"] }
  }
};

// Return coordinates - Reversed from onward routes for simplicity
const returnCoords = {
  "12138": trains["12137"].coords.slice().reverse(),
  "12369": trains["12370"].coords.slice().reverse(),
  "12487": trains["12488"].coords.slice().reverse(),
  "12556": trains["12555"].coords.slice().reverse(),
  "14732": trains["14731"].coords.slice().reverse(),
  "14610": trains["14609"].coords.slice().reverse()
};

// Initialize the Leaflet map
function initMap() {
  map = L.map('map').setView([25, 82], 5.5);
  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', { attribution: '© OpenStreetMap | LocoLogic AI Pro v14' }).addTo(map);
}

// Load onward train route
function loadTrain() {
  const train = document.getElementById('trainSelect').value;
  if (!train) return alert("Please select an onward train first.");
  currentTrain = train;
  currentDirection = "Onward";
  const data = trains[train];
  enableReturnSelect(data);
  updateMapAndStatus(data, "Onward");
}

// Load return train route
function loadReturnTrain() {
  if (!currentTrain) return alert("Load onward train first.");
  const returnNo = document.getElementById('returnTrainSelect').value;
  const onwardData = trains[currentTrain];
  const returnData = { 
    name: onwardData.returnName, 
    coords: returnCoords[returnNo], 
    stations: onwardData.stations.slice().reverse(),
    normalPath: onwardData.normalPath.split(' → ').reverse().join(' → ')
  };
  currentDirection = "Return";
  updateMapAndStatus(returnData, "Return");
}

// Enable return train select
function enableReturnSelect(data) {
  const returnSelect = document.getElementById('returnTrainSelect');
  returnSelect.innerHTML = `<option value="${data.returnNo}">${data.returnName}</option>`;
  returnSelect.disabled = false;
  document.getElementById('returnBtn').disabled = false;
}

// Update map and status display
function updateMapAndStatus(data, direction) {
  document.getElementById('status').innerHTML = `<strong style="color:#ff00ff;">${data.name}</strong><br>${data.normalPath} • ${direction} Journey`;
  document.getElementById('liveStatus').style.display = 'none';
  document.getElementById('reroutePanel').style.display = 'none';
  clearLayers();

  // Draw animated route line
  routeLayer = L.polyline(data.coords, { color: '#00ff9d', weight: 16, opacity: 0.9, dashArray: '30,30' }).addTo(map);
  animateDash();

  // Add starting marker
  trainMarker = L.marker(data.coords[0], { icon: trainIcon })
    .addTo(map).bindPopup(`<b>${data.name}</b><br>Normal Route`).openPopup();

  // Add markers for all stoppages
  data.coords.forEach((coord, index) => {
    if (index > 0) { // Skip starting point
      const marker = L.marker(coord, { icon: trainIcon })
        .addTo(map)
        .bindPopup(`<b>Stoppage:</b> ${data.stations[index]}`);
      stopMarkers.push(marker);
    }
  });

  map.fitBounds(routeLayer.getBounds().pad(0.4));
}

// Clear existing map layers
function clearLayers() {
  if (routeLayer) map.removeLayer(routeLayer);
  if (trainMarker) map.removeLayer(trainMarker);
  stopMarkers.forEach(m => map.removeLayer(m));
  stopMarkers = [];
}

// Animate the dashed route line
function animateDash() {
  let offset = 0;
  setInterval(() => { offset -= 5; routeLayer.setStyle({ dashOffset: offset }); }, 70);
}

// Fetch live train status from API
async function fetchLiveStatus() {
  const trainNo = document.getElementById('trainSelect').value || document.getElementById('returnTrainSelect').value || currentTrain;
  if (!trainNo) return alert("Select a train first.");

  if (API_KEY === 'YOUR_API_KEY_HERE') {
    document.getElementById('liveStatus').innerHTML = "Please insert your free API key from indianrailapi.com";
    document.getElementById('liveStatus').style.display = 'block';
    return;
  }

  document.getElementById('liveStatus').innerHTML = "Fetching live data...";
  document.getElementById('liveStatus').style.display = 'block';

  const today = new Date();
  const dd = String(today.getDate()).padStart(2, '0');
  const mm = String(today.getMonth() + 1).padStart(2, '0');
  const yyyy = today.getFullYear();
  const dateStr = yyyy + mm + dd;

  const url = `https://indianrailapi.com/api/v2/livetrainstatus/apikey/${API_KEY}/trainnumber/${trainNo}/date/${dateStr}/`;

  try {
    const response = await fetch(url);
    const result = await response.json();

    if (result.ResponseCode === "200") {
      let html = `<strong>Live Status: ${result.TrainName || result.TrainNumber}</strong><br>`;
      html += `Current Location: ${result.CurrentPosition || result.CurrentStation?.StationName || 'Data not available'}<br>`;
      html += `Status: ${result.Message || 'Running'}<br><br>`;
      html += `<strong>Recent Stations (last 5):</strong><ul>`;
      const route = result.TrainRoute || [];
      route.slice(-5).forEach(st => {
        html += `<li>${st.StationName} (${st.StationCode}) - Arr: ${st.ActualArrival || st.ScheduleArrival} | Dep: ${st.ActualDeparture || st.ScheduleDeparture} | Delay: ${st.DelayInArrival || 0}/${st.DelayInDeparture || 0} min</li>`;
      });
      html += `</ul>`;
      document.getElementById('liveStatus').innerHTML = html;
    } else {
      document.getElementById('liveStatus').innerHTML = `Error: ${result.Message || 'No data / Invalid key / Train not running today'}`;
    }
  } catch (e) {
    document.getElementById('liveStatus').innerHTML = "Network error or API unreachable. Check your internet or API key.";
    console.error(e);
  }
}

// Perform AI rerouting based on live status
async function aiReroute() {
  await fetchLiveStatus();
  const trainNo = document.getElementById('trainSelect').value || document.getElementById('returnTrainSelect').value;
  if (!trainNo) return alert("Select a train first.");

  const data = trains[trainNo] || { altPaths: trains[currentTrain]?.altPaths };
  const liveText = document.getElementById('liveStatus').innerText.toLowerCase();
  let delay = 0;
  const delayMatch = liveText.match(/delay.*?(\d+)/i);
  if (delayMatch) delay = parseInt(delayMatch[1]);

  let recommended = 1;
  let reason = "On time / minor delay - shortest path recommended";
  if (delay > 120) {
    recommended = Object.keys(data.altPaths).length;
    reason = `Major delay (${delay} min) - maximum bypass recommended`;
  } else if (delay > 60) {
    recommended = Math.ceil(Object.keys(data.altPaths).length / 2);
    reason = `Moderate delay (${delay} min) - alternate route suggested`;
  }

  const linksDiv = document.getElementById('rerouteLinks');
  linksDiv.innerHTML = `<p style="font-size:1.6em; color:#ff00ff;"><strong>AI Decision:</strong> ${reason}</p>`;
  Object.entries(data.altPaths).forEach(([num, [link, time]]) => {
    const isBest = parseInt(num) === recommended;
    const pathClass = `path${num}`;
    linksDiv.innerHTML += `
      <a href="${link}" target="_blank" class="path-link ${pathClass} ${isBest ? 'best' : ''}">
        ${isBest ? '★★ AI RECOMMENDED ★★ ' : ''}Path ${num} • ${time}
      </a>`;
  });
  document.getElementById('reroutePanel').style.display = 'block';
  document.getElementById('reroutePanel').scrollIntoView({ behavior: 'smooth' });
}

// Initialize map on load
window.onload = initMap;