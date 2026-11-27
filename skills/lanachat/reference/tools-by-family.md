# LanaChat tools by family

Generated from https://api.lanachat.ai/api/v1/openapi.json (281 tools). Do not edit by hand: run `python3 -I scripts/gen-reference.py`.
Grouping is by the main noun in the tool name. Call tools through the MCP server (or `POST /api/v1/tools/<name>`).

## account (6)

- `get_workspace_account_activity`: Read what one Telegram account of this workspace did lately, without sending anything or calling Telegram: last_outbound_at (its last message sent to a fan, by the AI or a person, any fan), last_inbound_at (the last fan message it received), outbound_count (messages it sent since the start of the window), new_conversations (fans whose first message on this account was recorded in the window: its fan.created events of that window)
- `get_workspace_account_persona`: Read one Telegram account's creator sheet as its replies read it: each field of the market and pool list with its value and where it comes from (creator, market, pool or account), the never-says lists of each level, and, with Location mirroring on, the city used while the fan's city is unknown
- `list_workspace_account_lore`: List a creator's lorebook entries per Telegram account, market or writing language (city ville, district quartier...): id, scope, scope_ref, grp, value, status (draft, published, off), version and journal
- `list_workspace_account_messages`: Read the new messages of one owned account, several (account_ids, 1–50) or every account of the model (both omitted), all fans together, in id order, with the same fields as get_workspace_messages plus account_id
- `publish_workspace_account_lore`: Serve the current version of a lorebook entry (publish=true; only ville and quartier for now) or switch it off (publish=false)
- `save_workspace_account_lore`: Create a lorebook draft for a creator (no entry_id) or write a new version of an entry (entry_id + expected_version)

## ai (20)

- `archive_ai_profile`: Reversibly hide an unused draft (archived=true, default) or restore it (archived=false)
- `check_ai_brain_last_chance`: Check a last chance draft without saving: the same refusals as a save (codes: audience_unknown, offer_unknown_kind, asset_not_paid, asset_missing, assets_empty, too_many_assets, duplicate_asset, price_out_of_range, fangate_invalid, duplicate_model_item, paid_offer_rights_required), the offer of each creator as priced, warnings, and how many fans of the AI Brain are in its audiences now
- `compare_ai_profile_versions`: Compare changed source documents between two immutable versions of an AI profile
- `create_ai_brain`: Create an AI Brain linked to no creator: new (built-in defaults or an approved template_id) or a copy of another AI Brain of this workspace (from_brain_id, the Console's Duplicate)
- `create_ai_profile`: Create a named independent draft from a model's current configuration or an exact existing profile version
- `delete_ai_brain`: Delete an AI Brain and everything that belongs to it (KYC, scripts schedule, objections, follow-ups, rules, sales strategy, prompts, psychology, last chance, KYC settings, saved copies, test sessions...) in one transaction: all of it or nothing, answered at once, and its id can then be used again
- `edit_ai_profile`: Validate or save a new immutable draft version with optimistic version checks
- `get_ai_brain_last_chance`: Read the last chance message of an AI Brain as the Console's Last chance tab does: enabled, audiences, text, offer, send_without_offer, revision (0 when none is saved), model_ids, and the limits (text length, items, price)
- `get_ai_brain_last_chance_results`: Read what the last chance of an AI Brain did over a period (default 30 days, at most 90): messages sent, replies, sales, in numbers only; Stars only with the sales-read permission
- `get_ai_profile`: Read a saved immutable profile version, editable documents, compiled pipeline, version history and last-publication snapshot metadata
- `get_workspace_ai_templates`: List approved AI onboarding templates available to this workspace, with immutable-content hashes
- `link_ai_brain`: Link a creator to an AI Brain of this workspace, or move her from her current AI Brain to this one (her old AI Brain and its settings stay, without her; her entry in the old AI Brain's script schedule is removed)
- `list_ai_brains`: List every AI Brain of the workspace, linked to a creator or not: brain_id, name, model_ids (creators it serves), account_ids (Telegram accounts that chose it for themselves), is_default (agency default), agency_default_model_ids (on the default AI Brain and at the top: creators linked to none that it serves), paused, documents (its saved documents), masked_documents (library documents hidden by a Console customization) and source_hash for the write tools
- `list_ai_profiles`: List saved AI profile variants and latest immutable versions
- `publish_ai_profile`: Validate or publish an exact draft version into its source model persona, scripts and active brain
- `rename_ai_brain`: Rename an AI Brain (name 1-60 characters)
- `restore_ai_profile_version`: Restore an earlier draft snapshot as a new immutable version, preserving all history
- `set_ai_brain_last_chance`: Save the last chance message of an AI Brain (the Console's Save), or switch it off with switch_off=true
- `setup_workspace_ai`: Link an unassigned model to a new AI Brain using built-in defaults or an approved template_id, with auto-reply off
- `unlink_ai_brain`: Unlink a creator from her AI Brain

## drive (5)

- `cancel_workspace_drive_import`: Apply a Google Drive import action to an existing scoped preview/job
- `get_workspace_drive_import`: Read import progress and each file's imported/skipped/failed state
- `list_workspace_drive_imports`: Read the last 20 Google Drive import jobs for a model
- `preview_workspace_drive_import`: Inspect a public Google Drive folder and its subfolders, or one shared file (/file/d/ link, imported into the chosen Vault folder), for one workspace model
- `start_workspace_drive_import`: Apply a Google Drive import action to an existing scoped preview/job

## dropp (7)

- `get_workspace_dropp_checkout_mode`: Read how the fan's Dropp Fans button opens the checkout for the agency: mode mini_app (default) or chat_link, mini_app_available (false = the LanaChat payment Mini App is not set up on this server, every offer is a chat link) and effective
- `get_workspace_dropp_connection`: Read the model's Dropp Fans connection: connected, ready to sell, via (agency or own key), profile, payment notifications and last sync
- `get_workspace_dropp_currency`: Read the currency of the agency's Dropp Fans links: dropp_currency auto (default: the market of the Telegram account that sells decides, euro area EUR, United Kingdom GBP, any other market USD), usd, eur or gbp
- `list_workspace_dropp_attention`: List the creators whose Dropp Fans sales are blocked (key refused, notifications, sync, quota) and the sales that need a person (not delivered, disputed, paid twice, refunded)
- `list_workspace_dropp_payments`: List the model's Dropp Fans payments (paid, refunded, disputed, duplicate), newest first: price_cents in the link's currency (USD, EUR or GBP), usd_minor, fx_rate and fx_date its USD value at the ECB rate of the sale's day (null while unknown)
- `set_workspace_dropp_checkout_mode`: Choose how the fan's Dropp Fans button opens the checkout: mini_app (default) or chat_link, for the agency, or for one creator with model_id (empty mode = follow the agency)
- `set_workspace_dropp_currency`: Choose the currency of the agency's Dropp Fans links: auto (default, by the market of the Telegram account that sells), usd, eur or gbp

## employee (3)

- `disable_workspace_employee`: Disable an employee with CAS, retaining audit history
- `save_workspace_employee`: Create or edit one employee with CAS
- `send_workspace_employee_invitation`: Explicitly send an email invitation to the saved employee

## fan (19)

- `backfill_workspace_fan_blocklist`: Put on the fan blocklist the fans of safety alerts raised before it existed: only alerts still open (needs_review) of a possible minor (declared or an age to check, not a stop sentence the model wrote alone) or a confirmed crisis stop
- `block_workspace_fan`: Put one fan on your agency's blocklist by hand, for example after a clear refund request: no Telegram account of your agency answers him any more
- `delete_workspace_fan`: Erase one fan's data in this agency (DPA erasure): messages, AI memory, lists, profile, consent
- `delete_workspace_fan_list`: Delete a fan list
- `export_workspace_fan`: Export everything this agency holds about one fan (all its creator accounts): conversation state, AI memory, lists, safety alert status, messages, spend consent; sales too with can_sales_read
- `get_workspace_fan_counts`: Read the fans of one creator (model_id) or of every creator, per Telegram account and per pool (creator × market × traffic source), as the Fans tab of Telegram > Accounts: fans, new fans today and over the last 7 UTC days (new_by_day, days), the 7 days before (new_prev_7d), buyers (Telegram Stars purchase or linked Fangate sale, once per fan) and the last new fan
- `get_workspace_fan_media_offers`: Before offering media to one fan, read for each Vault media whether this fan already paid for it (status paid) or still has a payable offer of it (status open), on every means: Stars, Fangate and Dropp Fans, AI and manual offers
- `get_workspace_fan_spending`: Read verified Telegram spending for an existing owned conversation, with a 90-day purchase tendency estimate and sample uncertainty
- `get_workspace_fan_timeline_memory`: Read sourced daily and general memory for an existing owned conversation
- `import_workspace_fan_history`: Preview then explicitly apply historical fans, text messages and media ownership
- `list_workspace_fan_blocklist`: Read your agency's fan blocklist: the fans no Telegram account of your agency answers any more (no reply, no follow-up, no read receipt), a new conversation included
- `list_workspace_fan_list_members`: Read the members a lead agent (timewaster / qualifier) put in one fan list: account, Telegram id, source
- `list_workspace_fan_lists`: List the workspace's fan lists with their revision and automation rule
- `save_workspace_fan_list`: Create a fan list (no id) or rename / change the rule of one (id + expected_revision)
- `sell_workspace_fan_offer`: Send one paid offer (Fangate or Dropp Fans payment link with Vault media and a price) to a fan: exactly what the Console's Sell button does, through the same code
- `set_workspace_fan_list_members`: Add fans to, or remove them from, one fan list by hand (manual membership, up to 50 per call)
- `set_workspace_fan_paused`: Explicitly pause/resume one owned fan after migration
- `set_workspace_fan_spend_consent`: Record or revoke already obtained explicit consent for the cross_agency_spend_signal purpose
- `unblock_workspace_fan`: Take one fan off your agency's blocklist (a false positive), with a note

## fangate (18)

- `create_workspace_fangate_pack`: Create a distinct Fangate checkout from 1–10 ready media jobs, with its own currency and price
- `get_workspace_fangate_checkout_mode`: Read how the fan's Fangate button opens the checkout for the agency: mini_app (default) or chat_link
- `get_workspace_fangate_connection`: Read the model's public Fangate connection status and currency
- `get_workspace_fangate_revenue`: Read the workspace's Fangate revenue for a period (at most 93 days), as the Console's Fangate revenue card
- `get_workspace_fangate_stars_fallback`: Read the Stars fallback of Fangate products (Console › Vault › Fangate, also shown on a Fangate step of Scripts): enabled, available, updated_at, and the offers of the last 7 days that fell back or were not sent (recent, recent_total)
- `get_workspace_fangate_wallet`: Read the model's Fangate wallet: available, hold, pending and total in minor units, and its currency
- `list_workspace_fangate_attention`: List the creators whose Fangate sales are blocked (key, notifications, sync) and the sales that need a person, as the Console's Fangate attention panel
- `list_workspace_fangate_jobs`: List locally stored Fangate jobs/packs with pending/ready/error state, prices and asset IDs
- `list_workspace_fangate_library`: List the media of the creator's Fangate library (the Console's Fangate library tab), to make one sellable from the Vault
- `list_workspace_fangate_library_folders`: List the folders of the creator's Fangate library (folder_id for list_workspace_fangate_library)
- `list_workspace_fangate_payments`: List the model's Fangate payments, newest first (status pending = waiting payments)
- `list_workspace_fangate_script_checkouts`: List the Fangate checkouts the engine prepares by itself for this creator's script steps (a Fangate price, or one price in dollars with rail account on a Fangate account), with their state, as the Scripts editor shows it on each step (GET /api/fangate/models/{model}/script-checkouts)
- `make_workspace_fangate_library_media_sellable`: Make one media of the creator's Fangate library sellable: creates its Fangate product with an explicit price and adds it to the Vault as a Fangate-only media (never free, never Stars)
- `prepare_workspace_fangate_media`: Prepare one model-owned Vault media for Fangate with an explicit monetary price
- `reconcile_workspace_fangate_payments`: Sync the model's Fangate sales of a period of at most 93 days (the Console's "Sync last 30 days"): missing payments are recorded, nothing is charged or refunded
- `set_workspace_fangate_checkout_mode`: Choose how the fan's Fangate button opens the checkout: mini_app (default) or chat_link, for the agency, or for one creator with model_id
- `set_workspace_fangate_stars_fallback`: Turn the Stars fallback of Fangate products on or off for the agency, as the Console's switch does: when a Fangate checkout cannot be offered, the AI offers the same media in Telegram Stars instead
- `update_workspace_fangate_job`: Refresh, reprice, retry, recover or prepare again an existing model-owned Fangate job

## licence (5)

- `assign_workspace_licence`: Give one Telegram account a licence: one from the stock first; with none left, a free licence, or (auto_renew on, which an access must ask for) ONE licence bought at the agency's price from its balance and assigned in the same step
- `list_workspace_licence_events`: Read the licence journal, newest first: for each line the account, the licence, what happened (assigned_stock, assigned_bought, auto_renew_on, auto_renew_off, stopped, renewed, renewal_waiting when the balance could not pay a renewal and the licence waits up to 24 h, renewal_failed when it ended unpaid), who (owner, mcp, system, platform), the amount in USD and when
- `list_workspace_licence_mcp_log`: Read the journal of the licences put on a Telegram account by an MCP access, newest first: which access (id and name then), which account (id, @handle), the licence, how it came (stock, free or bought from the balance), the amount in USD and when
- `remove_workspace_licence`: Take the running licence off one Telegram account: the account stops now (its AI replies pause, messages stay pending) and the licence goes back to the stock WITH the days it had left, ready to be given to another account (assign_workspace_licence takes those first)
- `set_workspace_licence_auto_renew`: Turn auto-renew on or off for the running licence of one Telegram account

## manual (3)

- `get_workspace_manual_payment_split`: Read one Telegram account's manual chat payment split: on or off, the share of each method (stars, fangate, dropp), each method's state for the account's creator (ready, not_connected, unavailable, not_available_yet: Dropp Fans is off on this server), and for the last 30 days the paid Live sends per method: suggested by the split, sent, sent after the person changed the preselected method (changed_by_hand), and sent as the Stars fallback of a failed Fangate send (fallback, part of sent)
- `list_workspace_manual_payment_splits`: List the manual chat payment splits of the workspace: per Telegram account, whether it is on and the share of fans whose paid offers sent by a person in Live start in Stars, Fangate or Dropp Fans
- `set_workspace_manual_payment_split`: Set one Telegram account's manual chat payment split (an A/B test by percentage for people chatting in Live): with enabled true, each fan gets a stable method from the shares (stars, fangate, dropp, adding up to 100, for example 34/33/33), the Console preselects it on every paid offer and the person may still change it; every paid Live send records the suggested and the sent method

## media (13)

- `abort_workspace_media_upload`: Abort an unfinished upload in this setup grant's workspace using the native Vault endpoint
- `analyze_workspace_media`: Analyze bounded JPEG samples for a saved photo/video with the configured Vault vision provider
- `begin_workspace_media_upload`: Begin or resume a file upload up to 2 GiB in this setup grant's workspace
- `complete_workspace_media_upload`: Finalize a fully uploaded media file using the native Vault validation and preparation queue
- `delete_workspace_media_asset`: Delete one media file from a creator's Vault, as the Console's Vault does (bin, then confirm)
- `get_workspace_media_asset`: Read one stored media file's metadata within a model and this setup grant's workspace
- `get_workspace_media_upload`: Read received part sizes/checksums and upload expiry
- `list_workspace_media_assets`: List paginated stored media files for one model in this setup grant's workspace
- `list_workspace_media_metadata`: Read scoped vault source metadata and its CAS revision
- `list_workspace_media_tags`: List media mood/time/folder/context tags with usage counts in this workspace or model; no fan messages
- `prepare_workspace_media_analysis`: Read analysis availability and the bounded sampling protocol for a saved photo/video
- `update_workspace_media_metadata`: Merge one media's name/description/tags/folder/tier/stars/AI analysis with CAS
- `update_workspace_media_tags`: Add/remove mood/time tags or set/clear folder and usage context on one media, preserving other tags and metadata

## model (3)

- `delete_workspace_model`: Delete a creator, as the Console's Creators page does (bin, then confirm)
- `save_workspace_model`: Create or edit one creator sheet (Console: Creators) with expected_revision from list_workspace_models
- `set_workspace_model_photo`: Use an uploaded image from this model as its profile photo, or clear it with an empty media_id

## payment (7)

- `create_workspace_payment_link`: Add a payment link to the workspace (the pages where fans pay the agency outside Telegram)
- `delete_workspace_payment_link`: Delete one payment link of the workspace
- `get_workspace_payment_fee_terms`: Read the payment provider fees of the agency (Fangate, Dropp): for each provider whether the agency uses it, the rate in force (public rate, or the rate LanaChat negotiated with the agency and since when), who pays each part (fan, creator, agency; a fan part never lowers the net), how the net is obtained (observed from the provider, the set rate, or legacy = the link price) and the net of a $100 sale
- `get_workspace_payment_fees`: Read what each payment provider takes, as the provider itself reports it with the agency's key: Fangate's part paid by the fan (added to the price) and its part taken from the agency (off the price), as a rate and a fixed part with the previews they come from, per connected creator; Dropp Fans exposes no fee (status unknown)
- `get_workspace_payment_method_stats`: Read, for each payment method (stars, fangate, dropp), the paid offers sent to fans in a period, how many of them were paid (even after the period), the conversion (paid / sent, null when nothing was sent) and the net revenue in USD millionths (net_usd_micros; net_complete false when a payment could not be converted), split by origin: ai (the AI or an automation using a key), human (a person in the Console) and campaign (Message+), plus a total per method
- `list_workspace_payment_links`: List the workspace's payment links (label, URL, creator or every creator, active, shared in chat)
- `update_workspace_payment_link`: Edit one payment link of the workspace (label, URL, creator, active, shared in chat)

## playground (3)

- `explain_playground_turn`: Explain why agents/rules were selected, blocked or not reached using diagnostics captured at the original turn
- `get_playground_conversation`: Read recent Playground messages, memory/state and archived per-turn agent traces without generating
- `list_playground_sessions`: Find recent UI and MCP Playground test sessions for a model

## pool (6)

- `get_workspace_pool_load`: Read the Pool load screen: how hard each Telegram account of the workspace sends against the hourly cap (the clock hour in progress, UTC), its history (window 24h or 7d in UTC hours, or a date range from/to of at most 93 days in the given timezone: hourly up to 7 days, daily beyond; sent_in_range is its total) and the load of each pool (creator × market × traffic source)
- `list_workspace_pool_alerts`: List the open pool alerts of the workspace, as the Console's bell: a pool about to be full or without a ready account (pool, market, traffic, creator, accounts, ready accounts, projected load, capacity, room for new fans)
- `list_workspace_pool_payment_modes`: List the default payment mode of each pool (creator x market x traffic source) of the workspace: how the AI asks fans to pay on the accounts of that pool that have no mode of their own
- `list_workspace_pool_persona`: List the creator sheets by market (creator x market, every traffic source) and by pool (creator x market x traffic source) of the workspace: the fields each one sets over the creator's own sheet (her nationality, city, hobbies
- `set_workspace_pool_payment_mode`: Set (or remove, with an empty payment_mode) the default payment mode of one pool, by payment provider: stars, fangate, stars_fangate, fangate_stars, dropp, dropp_stars or stars_dropp
- `set_workspace_pool_persona`: Write the creator sheet of one market (traffic_source empty) or one pool: the complete list of fields it sets (overrides), the others inherit; {} removes it

## referral (3)

- `get_referral_summary`: Read the referral (affiliation) programme of the workspace: whether it is eligible (workspace older than 30 days, a Telegram account under licence, at least $100 of net commission over 30 days), its referral code and link, the terms (share, 6 months, 12 months from $500 of gains), the gains pending, acquired and withdrawn, the next acquisition date and the number of referred workspaces
- `list_referral_earnings`: List the referral gains line by line, newest first: kind (earn, or reverse after a refund), the eligible commission of the sale (the part that earns), the gain, its date, when it is acquired and its state (pending, acquired, withdrawn)
- `list_referral_referrals`: List the workspaces the owner referred, newest first: masked name, sign-up date, the end of their 6 or 12 month window, months left, the commission counted and the gains earned

## script (20)

- `create_workspace_script`: Create a script for one creator, as Scripts › New script does, and publish it (a save of the Console: the same checks, history and publication)
- `delete_workspace_script`: Delete a script, as Scripts › ⋮ › Delete does
- `delete_workspace_script_folder`: Delete a folder, as folder › Delete does: no script is deleted, its scripts move to No folder
- `duplicate_workspace_script`: Duplicate a script, as Scripts › ⋮ › Duplicate does: every step is copied with new ids, the name becomes <name> (copy), and the FIRST step is emptied (only its delay is kept): write it with update_workspace_script before the copy is used
- `export_workspace_script`: Export one script as the Console's file (Scripts › ⋮ › Export): CSV (one row per step: script, step, delay, text, media by Vault file name, price) or JSON
- `get_workspace_script`: Read one script with every step as the Console stores it (text, media, delay, after N messages, price in Stars or one price in dollars with rail, Fangate price, discounts, messages after the media, paid / unpaid branches, translations), its ai_use, the warnings of each step (issues), not_ready (what it still needs before the AI may use it, [{code, step, text}], empty when ready) and the revision
- `get_workspace_script_choice_test`: Read the first-script choice test of this workspace (engine.scripts.choice_test), exactly as Statistics > Scripts shows it: for each Telegram account (its own figures and weights, never mixed with another account's) its mode (off, observe = the draw is recorded and not applied, act = the draw chooses the first script of a fan who never started one), its control batch (control_pct % of its new fans drawn at random among every script that may start, for ever) and, for each script, its share of the new fans in the control batch and in the performance part, its mature fans (window over), its fans still in their window, unlock (paid offers / offers sent in the windows), usd_per_fan with usd_per_fan_margin (95 %), p_best, its weight for the next hour and updated_at (the hour of the figures)
- `get_workspace_script_schedule`: Read the order, the activation and the return messages (relances de script) of one creator's scripts, on the document the engine reads: the agency's copy console.custom.schedule.<brain> when it is saved, else the library console.scripts.manager.<brain>
- `get_workspace_script_stats`: Read Statistics > Scripts exactly as the Console shows it
- `get_workspace_script_tier_stats`: Read, for each Telegram account and each paying step (tier) of its script, how many conversations were offered the step, how many paid, how many were refunded and the conversion (paid / proposed, null when nothing was proposed), exactly as Statistics > Scripts shows it
- `get_workspace_script_translations`: Read a script in another language, as the Scripts editor shows it: the languages of its creator's Telegram accounts (plus English) and, with language, each step's source text, pre-media text, post-media messages and follow-ups with the automatic translation prepared in the background (status ready, pending, failed, not_prepared or empty)
- `get_workspace_script_version`: Read one saved version of a script (list_workspace_script_versions)
- `list_workspace_script_folders`: List the folders of one creator in Console › Scripts: id, name, number of scripts, and the revision
- `list_workspace_script_step_fans`: List the fans of one step of a script's frame (get_workspace_script_stats with script_id), newest first: when they reached the step, and on a paying step whether they unlocked it (unlocked, refunded, offered, not_offered), on a free step whether they went on (continued, stopped)
- `list_workspace_script_versions`: Read the saved versions of one script, newest first (50 at most, 90 days), each with its date, who saved it (owner, team member, API or MCP access), whether it was a restore, and the whole script as it was saved
- `restore_workspace_script_version`: Bring a script back to one of its saved versions, as Scripts › History › Restore this version does: the restore is saved as a NEW version, nothing is deleted, the script keeps its id, creator and folder
- `save_workspace_script_folder`: Create a folder (no id) or rename one (id), as Scripts › New folder and folder › Rename do
- `set_workspace_script_ai_use`: Turn a script on or off for the AI, as the switch Used by the AI of Console › Scripts does (Core / Reserve in Auto, on / off in Planning)
- `set_workspace_script_schedule`: Change the order (priority 100 = Core or 50 = Reserve, the Console's two values), the activation (enabled) and the return messages (reentry) of some scripts of one creator, on the document the engine reads (saved as the agency's copy console.custom.schedule.<brain>, like Console › AI Brain › Scripts)
- `update_workspace_script`: Change one script, as the Scripts editor does: rename it, change its goal or language, add, remove, reorder or edit its steps

## sfs (8)

- `accept_workspace_sfs`: Share for Share: accept a proposal your agency received (status sent, slot still ahead)
- `cancel_workspace_sfs`: Share for Share: cancel a proposal of your agency, sent or received, still sent or scheduled
- `decline_workspace_sfs`: Share for Share: decline a proposal your agency received (status sent)
- `get_workspace_sfs_listing`: Share for Share: what your agency shows of its creators to the other agencies (visible, niche, languages, open, busy_until, public_id)
- `list_workspace_sfs_market`: Share for Share: browse the other agencies' creators open to a story swap, most active first, as the Console's SFS Marketplace
- `list_workspace_sfs_requests`: Share for Share: your agency's proposals, received (in) and sent (out), newest first, with their status (sent, scheduled, declined, cancelled, done), your creator and the other creator's public profile
- `propose_workspace_sfs`: Share for Share: propose a story swap between one of your creators and another agency's creator, as the Console does
- `update_workspace_sfs_listing`: Share for Share: change what your agency shows of one of its creators in the market (only the fields you send change)

## story (3)

- `create_workspace_story`: Post (or schedule) a Telegram story from a Vault photo or video to the creator's Telegram accounts, as the Console's Stories screen does, with up to 3 clickable link areas (areas); the engine paints a link's button when its area has a style, and crops a Vault photo of any size to 9:16 with crop
- `delete_workspace_story`: Cancel a scheduled or failed story, or take down a posted one, as the Console does: from every account, or only from account_ids
- `get_workspace_story_media`: Read the photo or video of one of this workspace's Telegram stories, or with thumb=true its thumbnail (a 384 px JPEG), for example to show it where the agency announces the story: mime, size, url and data_base64

## telegram (32)

- `add_workspace_telegram_account`: Create a Telegram account 'waiting for Telegram' on a bot ALREADY registered in this workspace, without its token (the Console's Add account > Use an existing bot): for a second account on the same bot, or a bot whose token you no longer have
- `connect_workspace_telegram_bot`: Register or repair this workspace bot's webhook
- `copy_workspace_telegram_account_settings`: Copy one account's settings onto another account of the SAME creator and workspace in one call: market, traffic source (and its label), persona overrides, AI Brain, output language and locale, adapt_to_fan_language, and daily_budget_usd only when this access has the money right (can_sales_read; otherwise it is reported in ignored)
- `get_workspace_telegram_account_profile`: Read the Telegram profile of one connected account (first_name, last_name, username, bio, has_photo; live=true when read from Telegram, else the name and username the engine remembers and bio null), which of name, username, bio and photo can be changed (can) and, for each one that cannot, the sentence saying why (blocked), and the limits (first_name_max 64, last_name_max 64, username 5-32, bio_max 140, photo JPEG up to 5 MB, 2.5 MB through MCP)
- `get_workspace_telegram_account_profile_photo`: Read one profile photo of a connected account (index from list_workspace_telegram_account_profile_photos, id = its id to make sure the list did not move): photo_base64 and mime
- `get_workspace_telegram_gifts`: Read whether a Telegram account converts the fans' gifts to Stars automatically, whether its bot has the Telegram Business right to do it (missing_rights, fix) and its latest gifts (stars, status pending, converted, failed, held or gone_unconverted (gone from Telegram without a conversion by the bot: no sale), error_code rights_missing, expired, telegram_error, telegram_refused, refunded, not_convertible, or safety_hold: a gift from a fan held for safety, with an age signal, or on the agency's blocklist (any of its accounts) is never converted nor billed, the agency is alerted)
- `get_workspace_telegram_location`: Read the Location tab of one Telegram account (Console: Edit > Location): identity = what wins for this account (city and neighbourhood, from which entry, account/market/language), sheet = the creator's sheet and the account's pool city (Pool details > City, persona_overrides.ville), variant = what a new conversation gets once location rules are on, nationality (read only: the engine's), and entries = the creator's location entries with id, scope, scope_ref, grp, value, status (draft, published, off) and version
- `get_workspace_telegram_media_readiness`: Read, account by account (each connected Telegram account and its bot), whether the large Vault files its scripts and catalogue can send are prepared on Telegram: ready (every large file can leave), total (large files it can send), threshold_mb and limit_mb, and missing[] for each file its bot cannot send yet (asset_id, media_ids, name, kind, size_mb, scripts, status pending | queued | running | retrying | needs_attention | waiting_destination | paused | bot_disabled | no_bot | too_large, last_error, auto_retries)
- `get_workspace_telegram_rights`: Read one connected Telegram account's Business rights as the engine stored them at its last connection or reconnect (can_reply, can_read_messages, can_delete_sent_messages, can_delete_all_messages, can_manage_stories, the profile and gift rights), whether the connection is active, can_reply_to_fans (every Manage Messages right on) with the missing ones, and the connection issue the Console shows
- `get_workspace_telegram_stars`: Read the Telegram Stars balance of each account of the workspace, as the Console's Telegram Accounts Stars column: account_id, username, kind (bot = a bot's own balance, its account_id being the BOT's record id; business = a Telegram account), balance_stars, available_stars, pending_stars, withdrawn_stars, withdrawing_stars, next_release_at, recent moves, error when Telegram could not be read; star_usd_micros (USD value of one Star in millionths) and hold_days
- `get_workspace_telegram_status`: Read this workspace bot's Telegram webhook health; no reconfiguration or messages
- `list_workspace_telegram`: List this workspace's Telegram bots and connected accounts without credentials or fan messages
- `list_workspace_telegram_account_profile_changes`: Read the history of the profile changes made from LanaChat on one Telegram account, newest first: for each line the date, who (actor kind owner, team, mcp or platform, with the team member's first name or the MCP access name), and for each field changed (name, username, bio, photo) the value before and after (texts cut to 200 characters; the photo itself is never kept, only after = changed or removed; before null = not known, as for a bio set before this history began)
- `list_workspace_telegram_account_profile_photos`: List the profile photos Telegram shows LanaChat for one connected account, the main one first (index 0, main=true): for each its index, id (Telegram's file_unique_id), width and height, and total
- `list_workspace_telegram_trash`: List the bots in this workspace's trash (removed by the Console's Remove bot or remove_workspace_telegram_bot): id, model_id, username, label, deleted_at (ms), and retention_days (7)
- `mark_workspace_telegram_account_banned`: Mark one Telegram account of this workspace as banned by Telegram (or deleted, frozen, restricted), when you know it (Telegram's notice, the account no longer opens)
- `publish_workspace_telegram_location`: Publish (action publish) or turn off (action off) one location entry, as the Console's Edit > Location > Publish / Turn off
- `recheck_workspace_telegram_account_rights`: Ask Telegram again for the Business rights of one account (as the Console's Check again in Edit > Profile, after the owner turned on Manage Profile or Manage Stories in Telegram > Settings > Telegram Business > Chat Automation > the bot), then read the profile: returns the profile read (blocked, can, missing_rights)
- `refresh_workspace_telegram_account_identity`: Read again from Telegram the @ (username) and the name of one connected account and remember them: for a @ or a name changed in the Telegram app, outside update_workspace_telegram_account_profile
- `register_workspace_telegram_bot`: Validate and store a Business bot for a model in this workspace
- `remove_workspace_telegram_account`: Soft-remove an owned managed account using its exact lifecycle version
- `remove_workspace_telegram_bot`: Send a bot to the trash, as the Console's Remove bot: its webhook is disarmed and it can be restored for 7 days (restore_workspace_telegram_bot)
- `restore_workspace_telegram_account`: Restore the visibility of an owned removed account using expected_removed_at and expected_lifecycle_version
- `restore_workspace_telegram_bot`: Bring a bot back from the trash, as the Console's Trash > Restore: enabled again with its saved token and webhook armed (a bot that was disabled when removed comes back disabled)
- `resync_workspace_telegram_bot`: Unblock a bot or account stuck 'waiting for Telegram' without removing it: arms the webhook again (Telegram replays what it still holds), re-reads every business connection this bot knows from Telegram and connects or updates the matching accounts (their rights, and their @ and name: a change is sent as the account.renamed event)
- `save_workspace_telegram_location`: Write the city (group ville) or neighbourhood (group quartier) of a creator for one account, its market or its writing language, as the Console's Edit > Location > Save: a new entry, or a new version of the existing one (expected_version required then)
- `set_workspace_telegram_gifts`: Switch on or off the automatic conversion of the fans' gifts to Stars on one Telegram account (on by default for an account added since 24 Nov 2026; an account switched off stays off)
- `set_workspace_telegram_payment_mode_bulk`: Give several Telegram accounts the same payment mode in one call, as the Console's Accounts > select > Payment… (the same checks as update_workspace_telegram_account payment_mode, account by account)
- `set_workspace_telegram_traffic_hold`: Hold or release the traffic of one Telegram account, as the Console's Pool load > Hold / Release
- `update_workspace_telegram_account`: Change an owned connected account label, enabled flag, output language/locale (empty inherits the model), market and traffic source (together they set its pool in the Console; a custom c_ source takes a traffic_label), per-account persona overrides (hobbies, punctuation, city, language), its clock (timezone, on its own: empty = its market's zone), its AI switch (ai_on: a new account is born off), its AI Brain (brain_id, on its own: an exception to its creator's, reset when her AI Brain changes), its weight in its pool (pool_weight, on its own: 0 to 1000 chosen by hand, null = automatic; 0 = no new fan), or its bot (bot_token: Replace bot token with a NEW bot; bot_id: Change bot to a bot already registered, no token; either way the account then waits for Telegram again), preserving its history and server-owned connection identity
- `update_workspace_telegram_account_profile`: Change the Telegram profile of one connected account from LanaChat: name (first_name + last_name together), username, bio, profile photo (photo_base64, a JPEG) or remove_photo
- `update_workspace_telegram_bot`: Change a workspace bot label or enabled flag

## tracking (15)

- `add_workspace_tracking_domain`: Add an own domain for tracking links (the service answers the DNS records to create)
- `create_workspace_tracking_link`: Create a tracking link for a connected Telegram account of the workspace (route_mode account) or for the pool of one of its accounts (route_mode pool, account_id = any account of the pool, account_ids = some of them), with its pixel and network postback settings (not their keys) and an optional own domain
- `delete_workspace_tracking_link`: Archive a tracking link: new clicks stop and the link leaves the totals; its stats stay readable and restore_workspace_tracking_link brings it back
- `disconnect_workspace_tracking_pixel`: Disconnect a workspace pixel: links without their own pixel stop sending events to that platform
- `get_workspace_tracking_analytics`: Read the tracking analytics of the workspace for a date range, as the Console's Analytics tab shows them: clicks and new conversations per day, where clicks come from (countries), devices (ios, android, other) and form factors (mobile, desktop, other), per link and in total
- `list_workspace_tracking_links`: List the workspace's tracking links (name, slug, public_url, traffic source, campaign, model, account, active) with their clicks and attributed conversations
- `list_workspace_tracking_pixel_history`: List, per completed UTC day (today is never shown), per tracking link, platform and event type, how many conversion events the workspace's links produced for that platform, newest day first, 200 rows per page: day, provider, event_kind, event_name, link_id, link_name, events
- `list_workspace_tracking_pixels`: List the workspace pixels (Tracking > Pixels & events > Workspace pixels): per platform (meta, tiktok, google, snap) its identifiers, events, enabled, status (configured or needs_setup) and the last 4 characters of its key
- `list_workspace_tracking_prefill`: List the prefilled message of each Telegram account (Tracking > Links > the gear next to New link): what a fan finds typed in Telegram when they open a tracking link
- `restore_workspace_tracking_link`: Bring an archived tracking link back
- `set_workspace_tracking_prefill`: Set the prefilled message of one Telegram account: one line, at least 2 words, 200 characters at most; empty text = back to the default greeting of the account's market
- `test_workspace_tracking_pixel`: Send ONE test event with the saved workspace pixel, in the platform's own test mode (Meta and TikTok need the test_event_code of their Test events view): nothing is counted, queued or stored, no fan data is used
- `update_workspace_tracking_link`: Change a tracking link: only the fields sent change (pixels and postbacks: the list sent replaces the list)
- `update_workspace_tracking_pixel`: Change a workspace pixel as the Console's "Meta pixel" dialog does: identifiers, events to send, enabled; what is left out stays as saved (enabled=false alone pauses it)
- `verify_workspace_tracking_domain`: Check the DNS records of an added tracking domain and activate it when they are right

## voice (12)

- `add_workspace_voice_fallback_phrases`: Add 1 to 50 voice note fallback phrases to the agency's list (200 phrases at most)
- `delete_workspace_voice_fallback_phrase`: Delete one voice note fallback phrase from the agency's list
- `get_workspace_voice_fallback`: Read the agency's voice note fallback phrases, as the Console shows them (AI Brain, next to the outage phrases): when a fan's voice note, audio or video note cannot be heard, one of these phrases is sent in the creator's voice so the chat keeps going
- `get_workspace_voice_notes`: Read the agency's voice notes setup: enabled on this server, provider key connected (last 4 characters only), provider plan as last read (characters used and limit), the monthly price and how the provider cost is estimated
- `get_workspace_voice_notes_stats`: Read the voice notes tracking of [from_ts, to_ts): hourly buckets per creator (voice notes sent by the AI, test notes, characters, seconds, LanaChat AI credits), totals per creator and for the agency, and the estimated provider cost from the plan price
- `list_workspace_voice_notes_creators`: List each creator's voice (voice_id, voice_name) and voice note frequency (off, rare, sometimes, often)
- `list_workspace_voice_notes_voices`: List the voices of the agency's voice provider account (voice_id, name, category)
- `reset_workspace_voice_fallback_phrases`: Put the shipped voice note fallback phrases back (30 in English, 30 in French, all enabled): the agency's own phrases and edits are lost, its on/off toggle stays
- `set_workspace_voice_fallback`: Switch the agency's voice note fallback on or off
- `set_workspace_voice_notes_creator`: Link a creator to a voice of the agency's provider account and choose how often the AI answers her fans with a voice note
- `set_workspace_voice_notes_price`: Set the monthly price of the agency's voice provider plan (US dollars) for the provider cost estimate, or clear it with null
- `update_workspace_voice_fallback_phrase`: Edit one voice note fallback phrase (text and/or enabled), with the Console's check and compare-and-set (expected_updated_at)

## webhook (5)

- `create_workspace_webhook`: Preview then create a signed HTTPS webhook
- `list_workspace_webhook_deliveries`: Read the last 100 delivery attempts/statuses for an owned webhook
- `retry_workspace_webhook_delivery`: Requeue a failed delivery with its same event ID
- `set_workspace_webhook_enabled`: Enable or disable a webhook using its current revision
- `test_workspace_webhook`: Queue a signed webhook.test event for one enabled endpoint

## writer (5)

- `add_workspace_writer_outage_phrases`: Add 1 to 50 of the agency's own writer-outage phrases
- `delete_workspace_writer_outage_phrase`: Delete one of the agency's own writer-outage phrases (the platform's phrases cannot be deleted)
- `get_workspace_writer_outage`: Read the agency's writer-outage phrases, as the Console shows them: the mode (custom or inherit: its own phrases are sent first; off: none), whether a phrase is sent today when a reply cannot be written (active, accounts_active, accounts_paused, paused, accounts, lanachat_phrases), the languages, the platform's enabled phrases and the agency's own phrases with their updated_at
- `set_workspace_writer_outage_mode`: Switch the agency's writer-outage phrases on (custom: its own phrases first, the platform's for the languages it did not write; inherit reads the same) or off (off: no phrase, the fan waits for the real reply)
- `update_workspace_writer_outage_phrase`: Edit one of the agency's own writer-outage phrases (text and/or enabled), with the Console's check and compare-and-set (expected_updated_at)

## other (60)

- `ack_workspace_safety_alert`: Acknowledge one of your agency's safety alerts with a note of what your team did
- `cancel_workspace_checkout`: Cancel one payment link already sent to a fan (Fangate or Dropp Fans), so it can no longer be paid: an offer sent at a wrong price, or to offer the media again at another price
- `configure_documents`: Validate or atomically publish edited source documents (Models, KYC, Scripts, script scheduling, Objections, Follow-ups, rules, sales strategy, prompts) of an AI Brain, by model_id or brain_id (an AI Brain linked to no creator included)
- `configure_engine`: Create/manage agents, assign them to phases, edit their prompts/settings and manage triggering rules
- `delete_workspace_message`: Delete one message the model's account sent to a fan, so it disappears from the fan's chat (an error of media or text)
- `extract_creator_profile`: Describe the creator in free text and/or attach a persona PDF or photos (base64, PDF/JPEG/PNG/WebP, at most 8 files; an MCP request is capped at 4 MiB, so keep files small); returns the proposed profile fields, the doubts and the source of each field
- `get_capabilities`: Inspect effective permissions, configuration limits and boundaries
- `get_configuration`: Read editable source documents, source_hash and the effective compiled agents/phases/triggers of an AI Brain: by model_id (her AI Brain; a creator linked to none reads the agency default AI Brain that serves her, with uses_agency_default=true: editing it edits the default of every creator listed in agency_default_model_ids) or by brain_id (any AI Brain of the workspace, linked to a creator or not; alone it returns only that AI Brain's documents, compiled with a creator it serves, else with a stand-in creator named in compiled_with_model_id)
- `get_conversation_variants`: Read the three conversation presets and their editable settings
- `get_schemas`: Get exact JSON schemas for agents, phases, triggers, conditions and engine overlays, plus editing instructions
- `get_topup`: Read one crypto top-up of the workspace and its payments (receipts): for each, what was sent, the fee and what goes to the balance, its status (confirming, credited, under_review), the public transaction hash, when it was seen and credited, and while it is confirming its confirmations out of confirmations_required when the engine knows them (shown only: the credit follows the status)
- `get_workspace_agency`: Read the agency settings saved from the Console (name, logo presence, timezone, display currency, default AI Brain, language of the e-mails) with the revision to pass to update_workspace_agency
- `get_workspace_balance`: Read the agency balance as the Billing screen shows it: can_send (false = Lana answers nobody), send_blocked_reason (balance_empty, billing_settlement_pending), the balance in USD, and with licences on the licences active, in stock (bought, not assigned) and accounts without a licence, plus how many licences the balance buys at the agency's price
- `get_workspace_commission`: Read Billing > Overview's month: number of sales and commission (less the fees refunded), in total and by sender (ai = sent by the AI, human = sent by a person on the team from Live, unrecorded = before this record existed), net sales, the volume tier
- `get_workspace_connection_guide`: Read the current agency MCP workflow, exact script schema, upload limits, migration and sales polling boundaries
- `get_workspace_content_schema`: Read editable setup fields, permissions, price limits and source-only behavior before making scoped changes
- `get_workspace_control_history`: Read durable pause/resume and model auto-reply history for one owned conversation
- `get_workspace_conversation_script_status`: Read where the script stands in one fan's conversation, as Live Convs shows it: script_status (state: not_started, running, awaiting_payment, conversation_pause, suspended, delivery_pending, completed..., with its reason, script and step), processing_status, conversation_holds, script_running, script_held and delivery_held
- `get_workspace_dashboard`: Read the agency Dashboard for a time range, exactly as the Console shows it: per creator activity, Telegram Stars, Fangate and Dropp Fans revenue (Dropp at the price of the link, before its fees), refunds, cohort revenue, recent sales and exchange rates
- `get_workspace_delivery_status`: Read all known delivery gates for an owned account/model without sending or calling a provider
- `get_workspace_jev_usage`: Read the V2.7 provider-attempt cost journal by classification/consistency/qualifier for an owned account
- `get_workspace_kyc_translations`: Read the KYC (discovery questions) of an AI Brain in another language, as the KYC editor shows it: the languages of the Telegram accounts that run this AI Brain (plus English), mode (scripted = the questions are sent as written; auto = the AI rewrites them in the fan's language and corrections do not apply; mixed) and, with language, each question with the automatic translation prepared in the background (status ready, pending, failed, not_prepared, empty, or joined when it exists for the whole question only), each message's own part (unchanged = the same text in this language, e.g
- `get_workspace_leaderboard_settings`: Read whether the agency takes part in the public leaderboard, and whether its name and earnings are shown
- `get_workspace_messages`: Read saved real messages of one fan on one owned account with ID pagination
- `get_workspace_onboarding_status`: Read the onboarding checklist (the Console's Get started) computed by the engine, per creator and for the agency: balance_positive, has_creator, brain_linked, telegram_connected, creator_ai_on, account_ai_on, licence_ok (true when licences are off), first_fan_replied, vault_has_media, script_active, tracking_link
- `get_workspace_sells_with`: Read, per creator, how the agency sells by default (stars, or fangate), the payment methods she may sell with (allowed_payments: dropp, fangate, stars; allowed_payments_source derived = never chosen, saved = chosen in Creators) and the Fangate declaration the engine uses for the media it prepares itself
- `get_workspace_send_translation`: Read whether what a person types in Live is sent in the fan's language (send translation), and how many texts left translated today
- `get_workspace_setup`: Read this MCP access's workspace setup capabilities and safe upload workflow
- `get_workspace_statistics`: Read the agency Statistics page, exactly as the Console computes it: totals, previous period, daily and hourly series, and one row per creator (revenue, sales, average sale, new conversations, conversion, AI and human replies, median first reply, paying fans)
- `import_workspace_scripts`: Import scripts for one creator from a CSV or JSON file, as Scripts › New script › Import a script does
- `list_models`: List saved models and their explicitly linked brains, AI modes and compilation status
- `list_topups`: List the workspace's crypto top-ups, newest first, as Billing > Top up shows them: id, status (preparing, waiting_payment, confirming, credited, partly_credited, under_review, expired, failed, closed), the amount asked, what arrived, the fee and what was credited (USD millionths, usd_micros), what is left to send, the coin and its network, the address to pay while it is open, its expiry
- `list_workspace_catchup_alerts`: List, for the last 7 days, the fans the workspace lost because their 24 h window closed while the AI was off, per account (account, count, conversation ids, last message time), as the Console's bell
- `list_workspace_conversations`: Read a paginated fan conversation roster for one owned account/model (every account of the model when account_id is omitted)
- `list_workspace_employees`: Read the workspace employee directory (each member with its role: admin, manager, chatter or a custom key, and full_name) and the roles a save may give
- `list_workspace_events`: Read the durable Telegram/Fangate sales event stream, plus safety.minor_alert events (identifiers only, no message content; listed and sent to webhooks only with can_fan_read, since they carry the fan's Telegram id), and on request the account, fan and delivery events (event_types; fan.created also requires can_fan_read)
- `list_workspace_fans`: Read fans of one owned Telegram account, or of every account of the model when account_id is omitted
- `list_workspace_ledger`: Read the Billing > Activity ledger, newest first: each line's date, kind (credit = top up, gift = starting credit or invitation credit (see label), sale_fee, fee_refund, licence_purchase), label, signed amount in USD, balance after, reference
- `list_workspace_licences`: Read the agency's licences: price, packs, licences in stock, the latest licence of each Telegram account (status, started_at, ends_at in UTC, period, period_anchor_day, auto_renew), accounts with or without a running licence, renewal alerts, and starting_licence (the welcome licence: status granted, pending_first_account, due or not_eligible; granted_at)
- `list_workspace_message_plus_campaigns`: List Message+ campaigns (steps, schedule, status, per-status recipient counts), optionally the saved presets and a model's audience summary
- `list_workspace_models`: Read model setup sheets in this workspace, with CAS revision
- `list_workspace_payments_to_refund`: List the Telegram Stars payments your agency should refund: a fan who paid twice for the same media
- `list_workspace_refund_history`: List every Telegram Stars refund your agency asked for, newest first, with the three checks that prove it went through: fan_refunded (Telegram's ledger shows the Stars back to the fan), sale_cancelled (the sale left the agency's billed sales) and commission_returned (our commission went back to the balance, only when the refund is within 7 days of the payment)
- `list_workspace_safety_alerts`: Read your agency's safety alerts: a possible minor or an age the fan has not confirmed, a fan in distress, or an illegal request or coercion, detected on your own Telegram accounts, and any payment made under one of these stops or by a fan on your fan blocklist (to refund by hand, category blocklist)
- `list_workspace_sales`: Poll owned sales of one account, several accounts (account_ids) or every account of the model (both omitted; removed accounts of the model included, their sales stay readable), optionally inside [from_ts, to_ts)
- `list_workspace_scripts`: List the scripts (Console › Scripts) of one creator or of every creator: id, creator, name, goal, number of steps, folder, dates, ai_use, the folders (agency owner's accesses) and the revision to send back with a change
- `list_workspace_stories`: List the workspace's Telegram stories, newest first (creator, status, media, caption, schedule, per-account result)
- `list_workspace_team_audit`: Read the agency team journal, newest first: who (owner, team member, API key or MCP access) changed team members, creators or AI Brain links, from which surface, and what changed
- `list_workspace_traffic_sources`: List the traffic sources a Telegram account can carry: the built-in ones (key, readable label, builtin true) and this workspace's custom ones (c_<slug> with their label, builtin false)
- `list_workspace_webhooks`: List this workspace's outgoing sales webhooks without secrets
- `playground_reply`: Generate a real isolated test reply and get all observable agent traces, collected facts and media actions
- `revision_history`: List edit history; optionally inspect before/after values for documents changed in a revision
- `rollback_revision`: Undo one revision without overwriting subsequent edits to the same documents
- `set_workspace_auto_reply`: Preview or explicitly enable/disable replies for a configured model in this workspace
- `set_workspace_delivery_mode`: Set Test/Live for this account's model and all its linked accounts
- `set_workspace_leaderboard_settings`: Set the leaderboard choice: participate, show_name, show_earnings (all three required)
- `set_workspace_licences`: Do one licence action on 1 to 50 Telegram accounts at once: assign (a licence from the stock first, else one bought from the balance when auto_renew is true), auto_renew_on, auto_renew_off, stop, or remove (the account stops now, the licence goes back to the stock with its remaining days, ready for another account, no refund)
- `set_workspace_sells_with`: Set how one creator sells (Console: Creators, step Identity, Payment methods)
- `set_workspace_send_translation`: Switch send translation on or off for the whole agency (enabled, required)
- `update_workspace_agency`: Edit the agency's General settings (name, logo, timezone, display currency, default AI Brain, language of the e-mails) with expected_revision, exactly as Agency settings > General does
