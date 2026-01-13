-- Customer Implementation Health Analyzer (CIHA) - Health Rules

-- Rule 1: Check for missing conversion IDs (High Impact: -40 pts)
SELECT 
    partner_id, 
    'Missing Conversion ID' as issue, 
    -40 as score_impact 
FROM partners 
WHERE conversion_id IS NULL OR conversion_id = '';

-- Rule 2: Check for inactive tag status (Medium Impact: -30 pts)
SELECT 
    partner_id, 
    'Tag Status Inactive' as issue, 
    -30 as score_impact 
FROM partners 
WHERE tag_status != 'active';

-- Rule 3: Check for unmapped events (Medium Impact: -30 pts)
SELECT 
    partner_id, 
    'Events Not Mapped' as issue, 
    -30 as score_impact 
FROM partners 
WHERE events_mapped != 'yes';

-- Calculate Score
-- Initial Score: 100
-- Final Score = 100 + SUM(score_impact)
