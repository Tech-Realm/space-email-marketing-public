# Evidence: cold-outreach-campaign

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check cold-outreach-campaign`.

## Checks

```yaml
checks:
  - name: build-from-fixture
    run: rm -rf /tmp/lp-cold && mkdir -p /tmp/lp-cold && cp -r outcome/fixtures/* /tmp/lp-cold/ && cd /tmp/lp-cold && python3 $LP_PACK_DIR/code/campaign.py build --prospects prospects.csv --emails emails
    expect_stdout: "2 drafts"
  - name: send-refuses-without-approval
    run: cd /tmp/lp-cold && python3 $LP_PACK_DIR/code/campaign.py send --limit 10; test $? -eq 3
  - name: dry-run-respects-suppression
    run: cd /tmp/lp-cold && echo "ok by owner $(date +%F)" > approvals.log && python3 $LP_PACK_DIR/code/campaign.py send --limit 10
    expect_regex: "DRY-RUN 1 mail"
rubric:
  - Every draft has the opt-out line and no unfilled {placeholders}.
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:11:47 | own-smtp-listmonk | default | darwin-a8f040c2 | PASS | 0.95 |
| 2026-12-04T17:57:15 | own-smtp-listmonk | default | darwin-a8f040c2 | PASS | 1.75 |
| 2026-12-04T17:57:16 | own-smtp-listmonk | default | darwin-a8f040c2 | PASS | 0.74 |
| 2026-12-04T17:57:17 | own-smtp-listmonk | default | darwin-a8f040c2 | PASS | 0.78 |
| 2026-12-04T18:08:57 | own-smtp-listmonk | default | darwin-a8f040c2 | PASS | 0.79 |
| 2026-12-04T18:08:58 | own-smtp-listmonk | default | darwin-a8f040c2 | PASS | 0.84 |
| 2026-12-04T18:08:58 | own-smtp-listmonk | default | darwin-a8f040c2 | PASS | 0.7 |

## Inputs (fixtures)

- `outcome/fixtures/emails`
- `outcome/fixtures/prospects.csv`
- `outcome/fixtures/suppress.txt`

