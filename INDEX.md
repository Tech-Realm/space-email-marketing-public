<!-- lp:generated:start -->
# Email & email marketing (public packs): pack index

Space `email-marketing-public` · category messaging-social · visibility public-approved · owner waleed

## email-marketing

### cold-outreach-campaign 1.0.0

Small, honest cold-email campaign: prospects CSV -> per-niche drafts -> approval gate -> capped daily sends with opt-out, suppression and a send log. Dry-run by default.

Goal: Send a small personalised campaign (10-50/day) to a prospects CSV without spamming: every mail has an opt-out line, replies/STOP are suppressed, nobody is mailed twice, and nothing goes out before a logged approval.

- path: `cold-outreach-campaign/`
- keys: MAIL_RELAY_URL, MAIL_RELAY_API_KEY
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via own-smtp-listmonk · reliability 7/7
<!-- lp:generated:end -->
