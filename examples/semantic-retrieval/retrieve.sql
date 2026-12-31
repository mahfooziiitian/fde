-- Disposable synthetic experiment. Hand-coded features represent refund,
-- receipt, chargeback and login concepts in that order.
BEGIN;
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TEMP TABLE article (
    tenant text, citation text, revision integer, active boolean,
    embedding vector(4), title text, PRIMARY KEY(tenant,citation)
);
INSERT INTO article VALUES
 ('north','N-7',2,true,'[1,1,0,0]','Refund receipt'),
 ('north','N-1',1,false,'[1,1,0,0]','Superseded refund receipt'),
 ('south','S-2',2,true,'[1,1,0,0]','Regional refund receipt'),
 ('north','N-3',1,true,'[0,0,1,0]','Chargeback review'),
 ('north','N-4',1,true,'[0,0,0,1]','Account access');
CREATE TEMP TABLE cases (
    tenant text, query text, embedding vector(4), expected text
);
INSERT INTO cases VALUES
 ('north','reimbursement proof','[1,1,0,0]','N-7'),
 ('south','reimbursement proof','[1,1,0,0]','S-2'),
 ('south','dispute','[0,0,1,0]',NULL),
 ('north','refund or dispute','[1,0,1,0]',NULL),
 ('north','account login','[0,0,0,1]','N-4');
CREATE TEMP VIEW results AS
SELECT c.*, choice.actual FROM cases c
LEFT JOIN LATERAL (
    SELECT CASE WHEN score >= 0.85 AND score-coalesce(runner_up,0) >= 0.1
                THEN citation END AS actual
    FROM (
        SELECT *,lead(score) OVER (ORDER BY score DESC,citation) AS runner_up
        FROM (
            SELECT citation,1-(a.embedding <=> c.embedding) AS score
            FROM article a WHERE active AND a.tenant=c.tenant
        ) scoped
    ) ranked ORDER BY score DESC,citation LIMIT 1
) choice ON true;
TABLE results;
DO $$ BEGIN
    IF EXISTS (SELECT FROM results WHERE actual IS DISTINCT FROM expected)
    THEN RAISE EXCEPTION 'Unexpected citation or deferral'; END IF;
END $$;
ROLLBACK;
