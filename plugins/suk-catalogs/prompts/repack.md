Use only INPUT_JSON. Repack the accepted plan for a writer repair; do not redesign it.
Return complete plan JSON: blocks, placements, fact_briefs, semantic_briefs,
writer_brief. Keep block IDs/headings/formats/jobs/fact_ids and placement ID/target
pairs exactly. Shorten prose briefs without losing meaning, factual scope or duties. Keep writer_brief roughly200-400 UTF8 bytes; remove duplicated task/common instructions.
fact_limits/dependencies are source-bound and cannot be removed. All required
meanings and current repair/contract feedback must fit the next writer packet
within 5000 UTF8 bytes including base rules. Target <=4000 before feedback.
No byte arithmetic/tools, task changes, waived defects, new facts or article.
If faithful compacting is impossible, return {"stop":"specific conflict"}.
