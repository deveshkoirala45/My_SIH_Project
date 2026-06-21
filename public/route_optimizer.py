import heapq
from collections import defaultdict
import math
from datetime import datetime, timedelta
import sys
import json

# ==================== COORDINATES ====================
stations_coords = {
    # Seemanchal Express (ANVT - JBN)
    'ANVT': (28.6620, 77.3135), 'GZB': (28.6700, 77.4300), 'ALJN': (27.8991, 78.0880),
    'TDL': (27.1639, 78.2218), 'CNB': (26.4499, 80.3317), 'PRYJ': (25.4517, 81.8463),
    'MZP': (25.1467, 82.5700), 'DDU': (25.2789, 83.0300), 'DLN': (25.5400, 83.6100),
    'DNR': (25.6436, 85.0444), 'PPTA': (25.6200, 85.1200), 'BJU': (25.4437, 85.9773),
    'BGS': (25.4300, 86.1300), 'KGG': (25.3833, 86.6167), 'NNA': (25.3900, 87.2500),
    'KIR': (25.3833, 87.8833), 'PRNA': (25.7800, 87.4800), 'ARQ': (26.2100, 87.3800),
    'FBG': (26.3400, 87.7300), 'JBN': (26.4000, 87.9700),

    # Punjab Mail (CSMT - FZR)
    'CSMT': (18.9399, 72.8351), 'DR': (19.0180, 72.8545), 'KYN': (19.2133, 73.1333),
    'KSRA': (19.4422, 73.4756), 'NS': (20.0036, 74.7722), 'MMR': (20.5633, 74.7733),
    'CSN': (21.0150, 75.1950), 'JL': (21.0050, 75.5650), 'BSL': (21.1500, 76.0300),
    'BAU': (21.3100, 76.2400), 'KNW': (21.8200, 76.3500), 'KIQ': (22.5700, 77.8500),
    'HD': (22.3300, 77.9300), 'BPF': (22.2800, 77.7300), 'ET': (22.6167, 77.7667),
    'RKMP': (23.2550, 77.4333), 'BPL': (23.2590, 77.4126), 'BHS': (23.6900, 77.8100),
    'GAB': (24.0800, 77.6200), 'BINA': (24.1700, 78.1300), 'LAR': (24.6900, 78.4300),
    'VGLJ': (25.4300, 78.7800), 'DAA': (26.2200, 78.4600), 'DBA': (25.8900, 78.3300),
    'GWL': (26.2200, 78.1800), 'MRA': (26.5000, 78.1800), 'DHO': (26.4000, 77.9300),
    'AGC': (27.1800, 78.0100), 'RKM': (27.1700, 77.9900), 'MTJ': (27.4800, 77.6500),
    'KKDE': (28.0400, 77.3200), 'FDB': (28.4000, 77.3100), 'NZM': (28.5900, 77.2500),
    'NDLS': (28.6400, 77.2200), 'DKZ': (28.6700, 77.1800), 'SSB': (28.6800, 77.1600),
    'BGZ': (28.6900, 77.0200), 'ROK': (28.8945, 76.6099), 'JIND': (29.3135, 76.3142),
    'NRW': (29.5983, 76.1197), 'TNA': (29.7036, 75.9042), 'JHL': (29.4842, 75.9778),
    'BRT': (29.8200, 75.7000), 'BLZ': (29.9100, 75.5700), 'MSW': (29.9800, 75.4000),
    'MUR': (30.0300, 74.5200), 'BTI': (30.2114, 74.9457), 'GNA': (30.4300, 74.4600),
    'GJS': (30.4600, 74.5500), 'KKP': (30.5800, 74.6200), 'FDK': (30.6600, 74.7500),
    'FZR': (30.9500, 74.6200),

    # Kumbh Express 12370 (DDN -> HWH)
    'DDN': (30.3165, 78.0322), 'RKSH': (29.9819, 77.8898), 'TPZ': (29.9470, 77.4900),
    'SRE': (29.9700, 77.5510), 'MB': (28.9800, 77.7070), 'CNB': (26.4499, 80.3317),
    'LKO': (26.8467, 80.9462), 'PRYJ': (25.4517, 81.8463), 'DDU': (25.2789, 83.0300),
    'BXR': (25.5750, 83.9800), 'ARA': (25.4467, 84.8267), 'PNBE': (25.5958, 85.1345),
    'MKA': (25.5633, 85.9167), 'KIUL': (25.2333, 86.0833), 'JAJ': (24.7667, 86.0833),
    'JSME': (24.4667, 86.0333), 'CRJ': (23.8500, 86.2333), 'ASN': (23.6833, 86.9500),
    'KAN': (22.9833, 87.8500), 'HWH': (22.5726, 88.3639),

    # Kumbh Express 12369 (HWH -> DDN)
    'HWH': (22.5726, 88.3639), 'KAN': (22.9833, 87.8500), 'ASN': (23.6833, 86.9500),
    'CRJ': (23.8500, 86.2333), 'JSME': (24.4667, 86.0333), 'JAJ': (24.7667, 86.0833),
    'KIUL': (25.2333, 86.0833), 'MKA': (25.5633, 85.9167), 'PNBE': (25.5958, 85.1345),
    'ARA': (25.4467, 84.8267), 'BXR': (25.5750, 83.9800), 'DDU': (25.2789, 83.0300),
    'PRYJ': (25.4517, 81.8463), 'LKO': (26.8467, 80.9462), 'CNB': (26.4499, 80.3317),
    'MB': (28.9800, 77.7070), 'SRE': (29.9700, 77.5510), 'TPZ': (29.9470, 77.4900),
    'RKSH': (29.9819, 77.8898), 'DDN': (30.3165, 78.0322),

    # Gorakhdham Express 12555 (GKP -> BTI)
    'GKP': (26.7606, 83.3734), 'KLD': (26.7740, 83.0750), 'BST': (26.7880, 82.7530),
    'MUR': (26.8490, 82.4040), 'GD': (27.1330, 81.9490), 'BLP': (27.4250, 82.1840),
    'BBK': (26.9250, 81.1780), 'LKO': (26.8467, 80.9462), 'HRI': (27.3930, 80.1310),
    'SZP': (27.6170, 79.9090), 'BE': (28.3670, 79.4300), 'MB': (28.8380, 78.7740),
    'NBD': (29.6120, 78.3420), 'LRJ': (29.9870, 77.8810), 'SRE': (29.9700, 77.5510),
    'YNK': (30.1320, 77.2770), 'UMB': (30.3820, 76.7750), 'LDH': (30.9000, 75.8570),
    'JUC': (31.3260, 75.5760), 'PGW': (31.2180, 75.7700), 'BTI': (30.2114, 74.9457),

    # Gorakhdham Express 12556 (BTI -> GKP)
    'BTI': (30.2114, 74.9457), 'PGW': (31.2180, 75.7700), 'JUC': (31.3260, 75.5760),
    'LDH': (30.9000, 75.8570), 'UMB': (30.3820, 76.7750), 'YNK': (30.1320, 77.2770),
    'SRE': (29.9700, 77.5510), 'LRJ': (29.9870, 77.8810), 'NBD': (29.6120, 78.3420),
    'MB': (28.8380, 78.7740), 'BE': (28.3670, 79.4300), 'SZP': (27.6170, 79.9090),
    'HRI': (27.3930, 80.1310), 'LKO': (26.8467, 80.9462), 'BBK': (26.9250, 81.1780),
    'BLP': (27.4250, 82.1840), 'GD': (27.1330, 81.9490), 'MUR': (26.8490, 82.4040),
    'BST': (26.7880, 82.7530), 'KLD': (26.7740, 83.0750), 'GKP': (26.7606, 83.3734),
}

# ==================== GRAPH (Travel Time in Minutes) ====================
graph = defaultdict(dict)

# Seemanchal Express 12488/12487
seemanchal_edges = [
    ('ANVT','GZB',4),('GZB','ALJN',63),('ALJN','TDL',48),('TDL','CNB',103),
    ('CNB','PRYJ',125),('PRYJ','MZP',80),('MZP','DDU',39),('DDU','DLN',57),
    ('DLN','DNR',78),('DNR','PPTA',17),('PPTA','BJU',130),('BJU','BGS',16),
    ('BGS','KGG',45),('KGG','NNA',67),('NNA','KIR',58),('KIR','PRNA',35),
    ('PRNA','ARQ',38),('ARQ','FBG',28),('FBG','JBN',45),
]

# Punjab Mail 12137/12138
punjab_edges = [
    ('CSMT','DR',12),('DR','KYN',45),('KYN','KSRA',70),('KSRA','NS',73),
    ('NS','MMR',52),('MMR','CSN',46),('CSN','JL',70),('JL','BSL',37),
    ('BSL','BAU',48),('BAU','KNW',84),('KNW','KIQ',48),('KIQ','HD',21),
    ('HD','BPF',30),('BPF','ET',79),('ET','RKMP',88),('RKMP','BPL',17),
    ('BPL','BHS',40),('BHS','GAB',26),('GAB','BINA',69),('BINA','LAR',50),
    ('LAR','VGLJ',65),('VGLJ','DAA',29),('DAA','DBA',23),('DBA','GWL',33),
    ('GWL','MRA',35),('MRA','DHO',65),('DHO','AGC',40),('AGC','RKM',13),
    ('RKM','MTJ',32),('MTJ','KKDE',31),('KKDE','FDB',79),('FDB','NZM',20),
    ('NZM','NDLS',30),('NDLS','DKZ',29),('DKZ','SSB',14),('SSB','BGZ',18),
    ('BGZ','ROK',30),('ROK','JIND',48),('JIND','NRW',37),('NRW','TNA',21),
    ('TNA','JHL',16),('JHL','BRT',13),('BRT','BLZ',14),('BLZ','MSW',15),
    ('MSW','MUR',16),('MUR','BTI',54),('BTI','GNA',22),('GNA','GJS',15),
    ('GJS','KKP',16),('KKP','FDK',17),('FDK','FZR',75),
]

# Kumbh Express 12370/12369
kumbh_edges = [
    ('DDN', 'RKSH', 60), ('RKSH', 'TPZ', 45), ('TPZ', 'SRE', 60), ('SRE', 'MB', 180), ('MB', 'CNB', 210),
    ('CNB', 'LKO', 60), ('LKO', 'PRYJ', 210), ('PRYJ', 'DDU', 120), ('DDU', 'BXR', 90), ('BXR', 'ARA', 60),
    ('ARA', 'PNBE', 90), ('PNBE', 'MKA', 120), ('MKA', 'KIUL', 90), ('KIUL', 'JAJ', 60), ('JAJ', 'JSME', 60),
    ('JSME', 'CRJ', 120), ('CRJ', 'ASN', 90), ('ASN', 'KAN', 180), ('KAN', 'HWH', 120),
]

# Gorakhdham Express 12555/12556
gorakhdham_edges = [
    ('GKP', 'KLD', 30), ('KLD', 'BST', 30), ('BST', 'MUR', 45), ('MUR', 'GD', 60), ('GD', 'BLP', 60),
    ('BLP', 'BBK', 90), ('BBK', 'LKO', 45), ('LKO', 'HRI', 90), ('HRI', 'SZP', 60), ('SZP', 'BE', 60),
    ('BE', 'MB', 60), ('MB', 'NBD', 90), ('NBD', 'LRJ', 60), ('LRJ', 'SRE', 30), ('SRE', 'YNK', 45),
    ('YNK', 'UMB', 60), ('UMB', 'LDH', 90), ('LDH', 'JUC', 60), ('JUC', 'PGW', 30), ('PGW', 'BTI', 60),
]

for u, v, w in seemanchal_edges + punjab_edges + kumbh_edges + gorakhdham_edges:
    graph[u][v] = w
    graph[v][u] = w

# ==================== HELPER FUNCTIONS ====================
def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def heuristic(a, b):
    if a not in stations_coords or b not in stations_coords:
        return 0
    lat1, lon1 = stations_coords[a]
    lat2, lon2 = stations_coords[b]
    dist_km = haversine(lat1, lon1, lat2, lon2)
    return int((dist_km / 80) * 60)  # ~80 km/h average

def a_star(start, goal):
    open_set = []
    heapq.heappush(open_set, (heuristic(start, goal), 0, start))
    came_from = {}
    g_score = {start: 0}

    while open_set:
        _, current_g, current = heapq.heappop(open_set)
        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.append(start)
            return path[::-1], current_g

        for neighbor, weight in graph[current].items():
            tentative_g = current_g + weight
            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f = tentative_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f, tentative_g, neighbor))
    return None, float('inf')

# ==================== TRAIN SCHEDULES ====================
DESTINATIONS = {
    12488: 'JBN', 12487: 'ANVT',
    12137: 'FZR', 12138: 'CSMT',
    12370: 'HWH', 12369: 'DDN',
    12555: 'BTI', 12556: 'GKP',
}

schedules = {
    12488: {'ANVT': (None,490), 'GZB': (497,499), 'ALJN': (580,582), 'TDL': (650,652), 'CNB': (850,855),
            'PRYJ': (1015,1020), 'MZP': (1095,1097), 'DDU': (1185,1195), 'DLN': (1238,1240),
            'DNR': (1378,1380), 'PPTA': (1395,1405), 'BJU': (1615,1625), 'BGS': (1641,1643),
            'KGG': (1681,1683), 'NNA': (1750,1752), 'KIR': (1835,1845), 'PRNA': (1880,1885),
            'ARQ': (1932,1937), 'FBG': (1960,1965), 'JBN': (2030,None)},
    12487: {'JBN': (None,1245), 'FBG': (1290,1295), 'ARQ': (1328,1333), 'PRNA': (1365,1370),
            'KIR': (1425,1435), 'NNA': (1515,1517), 'KGG': (1584,1586), 'BGS': (1626,1628),
            'BJU': (1665,1675), 'PPTA': (1905,1915), 'DNR': (1922,1924), 'DLN': (2064,2066),
            'DDU': (2124,2134), 'MZP': (2224,2226), 'PRYJ': (2295,2300), 'CNB': (2655,2660),
            'TDL': (2780,2782), 'ALJN': (2830,2832), 'GZB': (2913,2915), 'ANVT': (2950,None)},
    12137: {'CSMT': (None,1175), 'DR': (1187,1190), 'KYN': (1235,1238), 'KSRA': (1308,1311),
            'NS': (1381,1383), 'MMR': (1435,1438), 'CSN': (1484,1486), 'JL': (1556,1558),
            'BSL': (1595,1600), 'BAU': (1648,1650), 'KNW': (1734,1737), 'KIQ': (1785,1787),
            'HD': (1806,1808), 'BPF': (1836,1838), 'ET': (1917,1927), 'RKMP': (2005,2007),
            'BPL': (2024,2029), 'BHS': (2069,2071), 'GAB': (2097,2099), 'BINA': (2168,2173),
            'LAR': (2223,2225), 'VGLJ': (2288,2296), 'DAA': (2317,2319), 'DBA': (2342,2344),
            'GWL': (2377,2379), 'MRA': (2414,2416), 'DHO': (2481,2483), 'AGC': (2523,2528),
            'RKM': (2541,2543), 'MTJ': (2575,2580), 'KKDE': (2611,2613), 'FDB': (2692,2694),
            'NZM': (2714,2716), 'NDLS': (2744,2759), 'DKZ': (2794,2796), 'SSB': (2808,2810),
            'BGZ': (2826,2828), 'ROK': (2856,2858), 'JIND': (2924,2926), 'NRW': (2971,2973),
            'TNA': (2992,2994), 'JHL': (3013,3015), 'BRT': (3026,3028), 'BLZ': (3042,3044),
            'MSW': (3057,3059), 'MUR': (3073,3075), 'BTI': (3129,3139), 'GNA': (3161,3163),
            'GJS': (3178,3180), 'KKP': (3196,3198), 'FDK': (3213,3215), 'FZR': (3290,None)},
    12138: {'FZR': (None,1315), 'FDK': (1337,1339), 'KKP': (1354,1356), 'GJS': (1372,1374),
            'GNA': (1389,1391), 'BTI': (1425,1435), 'MUR': (1489,1491), 'MSW': (1505,1507),
            'BLZ': (1520,1522), 'BRT': (1536,1538), 'JHL': (1554,1556), 'TNA': (1577,1579),
            'NRW': (1598,1600), 'JIND': (1650,1652), 'ROK': (1715,1717), 'BGZ': (1745,1747),
            'SSB': (1765,1767), 'DKZ': (1782,1784), 'NDLS': (1815,1830), 'FDB': (1880,1882),
            'KKDE': (1948,1950), 'MTJ': (2003,2008), 'RKM': (2030,2032), 'AGC': (2050,2055),
            'DHO': (2115,2117), 'MRA': (2151,2153), 'GWL': (2199,2201), 'DBA': (2236,2238),
            'DAA': (2261,2263), 'VGLJ': (2323,2331), 'LAR': (2366,2368), 'BINA': (2435,2440),
            'GAB': (2502,2504), 'BHS': (2530,2532), 'BPL': (2575,2580), 'RKMP': (2593,2595),
            'ET': (2675,2685), 'BPF': (2764,2766), 'HD': (2794,2796), 'KIQ': (2816,2818),
            'KNW': (2868,2871), 'BAU': (2958,2960), 'BSL': (3008,3013), 'JL': (3051,3053),
            'CSN': (3121,3123), 'MMR': (3173,3178), 'NS': (3230,3235), 'KYN': (3372,3375),
            'DR': (3422,3425), 'CSMT': (3475,None)},

    # Kumbh 12370 DDN->HWH (minutes from 00:00 on day 1; dep DDN ~1260 min = 21:00)
    12370: {'DDN': (None, 1260), 'RKSH': (1320, 1325), 'TPZ': (1365, 1370), 'SRE': (1425, 1440),
            'MB': (1620, 1635), 'CNB': (1845, 1900), 'LKO': (1960, 1975), 'PRYJ': (2185, 2200),
            'DDU': (2320, 2340), 'BXR': (2410, 2415), 'ARA': (2470, 2475), 'PNBE': (2560, 2580),
            'MKA': (2670, 2675), 'KIUL': (2790, 2805), 'JAJ': (2850, 2855), 'JSME': (2910, 2920),
            'CRJ': (2980, 2985), 'ASN': (3070, 3100), 'KAN': (3190, 3195), 'HWH': (3310, None)},

    # Kumbh 12369 HWH->DDN (dep HWH 13:00 = 780 min)
    12369: {'HWH': (None, 780), 'KAN': (900, 905), 'ASN': (990, 1020), 'CRJ': (1110, 1115),
            'JSME': (1195, 1205), 'JAJ': (1265, 1270), 'KIUL': (1325, 1340), 'MKA': (1465, 1470),
            'PNBE': (1580, 1600), 'ARA': (1690, 1695), 'BXR': (1750, 1755), 'DDU': (1825, 1845),
            'PRYJ': (1965, 1980), 'LKO': (2205, 2220), 'CNB': (2280, 2295), 'MB': (2505, 2520),
            'SRE': (2700, 2715), 'TPZ': (2775, 2780), 'RKSH': (2820, 2825), 'DDN': (2880, None)},

    # Gorakhdham 12555 GKP->BTI (dep GKP 16:20 = 980 min)
    12555: {'GKP': (None, 980), 'KLD': (1010, 1012), 'BST': (1042, 1045), 'MUR': (1090, 1092),
            'GD': (1150, 1155), 'BLP': (1215, 1217), 'BBK': (1305, 1307), 'LKO': (1350, 1370),
            'HRI': (1460, 1462), 'SZP': (1520, 1522), 'BE': (1580, 1585), 'MB': (1645, 1650),
            'NBD': (1740, 1742), 'LRJ': (1800, 1805), 'SRE': (1835, 1850), 'YNK': (1895, 1897),
            'UMB': (1955, 1975), 'LDH': (2065, 2080), 'JUC': (2140, 2145), 'PGW': (2175, 2177),
            'BTI': (2235, None)},

    # Gorakhdham 12556 BTI->GKP (dep BTI 16:30 = 990 min)
    12556: {'BTI': (None, 990), 'PGW': (1050, 1052), 'JUC': (1080, 1085), 'LDH': (1145, 1160),
            'UMB': (1250, 1265), 'YNK': (1355, 1357), 'SRE': (1402, 1417), 'LRJ': (1447, 1452),
            'NBD': (1510, 1512), 'MB': (1600, 1605), 'BE': (1665, 1670), 'SZP': (1728, 1730),
            'HRI': (1790, 1792), 'LKO': (1880, 1900), 'BBK': (1943, 1945), 'BLP': (2033, 2035),
            'GD': (2095, 2100), 'MUR': (2158, 2160), 'BST': (2205, 2208), 'KLD': (2238, 2240),
            'GKP': (2270, None)},
}

def compute_reroute(train_id, current_station, delay_min=0):
    train_id = int(train_id)
    if train_id not in schedules:
        return {"error": "Unknown train"}
    if current_station not in schedules[train_id]:
        return {"error": "Station not on this train"}

    schedule = schedules[train_id]
    arr, dep = schedule[current_station]
    if dep is None:
        return {"error": "Already at destination"}

    goal = DESTINATIONS.get(train_id)
    if not goal:
        return {"error": "No destination defined"}

    path, travel_time = a_star(current_station, goal)
    if not path:
        return {"error": "No path found"}

    start_min = dep + delay_min
    base_date = datetime(2025, 11, 28)
    cum_min = start_min
    details = []

    for i, st in enumerate(path):
        if i > 0:
            prev = path[i-1]
            cum_min += graph[prev][st]
        halt = 2 if st != goal and st in schedule and schedule[st][0] is not None else 0
        cum_min += halt

        total_min = int(cum_min)
        days = total_min // 1440
        mins_today = total_min % 1440
        dt = base_date + timedelta(minutes=mins_today, days=days)
        details.append({
            "station": st,
            "estimated_time": dt.strftime("%H:%M") + (f" (+{days}d)" if days else "")
        })

    return {
        "path": path,
        "path_coords": [stations_coords.get(s, [0,0]) for s in path],
        "route_details": details,
        "total_travel_time_min": travel_time,
        "estimated_arrival": details[-1]["estimated_time"],
        "delay": delay_min,
        "used_alternative": False  # placeholder
    }

# ==================== CLI ENTRYPOINT ====================
if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(json.dumps({"error": "Usage: route_optimizer.py <train> <current> [delay]"}))
        sys.exit(1)

    if sys.argv[1] == "--stations":
        train = int(sys.argv[2])
        stations = list(schedules.get(train, {}).keys())
        print(json.dumps(stations))
        sys.exit(0)

    train_id = sys.argv[1]
    current = sys.argv[2]
    delay = int(sys.argv[3]) if len(sys.argv) > 3 else 0

    result = compute_reroute(train_id, current, delay)
    print(json.dumps(result, ensure_ascii=False))