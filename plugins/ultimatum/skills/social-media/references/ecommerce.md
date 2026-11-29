# Selling a product with organic short videos

Read this when the user wants to sell physical products online (dropshipping or a small Shopify store) and drive buyers with short videos instead of paid ads. It covers picking a product, connecting the store, making AI videos and reading the numbers. Posting itself still goes through steps 3 to 6 of the skill.

The method in short: **store → product → videos → post and test → cut or scale by the numbers.** The product is chosen for how well it can be shown in a video, and the numbers decide what stays.

## 1. Connect the store

The user's Shopify store may live on a different login from the one Claude or Composio is signed into. Ask which way they want; never ask them to paste a password or token into the chat.

| Way | When | Steps |
|---|---|---|
| **A. Add this login as staff** | They own the store and can log in to it | In the store's Shopify admin, open the users or staff settings and invite the email this setup uses, with product and order rights only. Accept the invite, then connect as usual. The store owner stays the owner. |
| **B. Claude connector** | They use Claude's own Shopify connector | In Claude's settings, open Connectors, pick Shopify and sign in with **the store's** Shopify login, not the Claude one. A private browser window stops the wrong account from signing in by itself. |
| **C. Composio** | They prefer Composio (the user's default) | Composio has no ready-made Shopify sign-in, so the user sets one up once in the Composio dashboard (Connect apps → Shopify). That needs a custom app made in the store's admin with an Admin API token. The token is typed into Composio only, never into chat, the repo or a prompt. Then run `COMPOSIO_MANAGE_CONNECTIONS` with `shopify` again and give the user the link. |
| **D. A store app** | They use a dropshipping app (such as AutoDS) that links to the store | Link the app from inside the store's admin while signed in to the store's account. If the app has its own Claude connector, connect it the same way as B. |

Shopify's menu names change. Check the current help page before giving exact clicks, and say what you checked. Before any write (new product, price change, publish), show what will change and wait for a yes. Start new products as drafts.

## 2. Pick the product

Score each candidate 0 to 2 on every line. Test only products with 8 or more out of 10 and no zero on margin.

| Test | 2 means | How to check |
|---|---|---|
| **Emotional hook** | The first two seconds can show a moment people feel at once: a fall, a hurt pet, a worried parent, a mess | Write the opening shot in one line. If it needs explaining, score lower. |
| **Real, urgent problem** | Someone has the problem now and the product plainly fixes it | Name the person and the moment. "Nice to have" scores 0. |
| **Proof it can spread** | Videos of it or its problem already get views | Search TikTok, Reels and Shorts for the problem words, sorted by most popular. Note three links and their view counts. |
| **Margin** | Price is at least about twice the landed cost (product + shipping + fees) | Write cost, shipping, price and margin as numbers from the supplier page. |
| **Easy to show** | One clip shows the before and after | Sketch the 3 shots. |

Trending is a good sign, not a warning: it means people already watch this. Live data tools (Composio has TikTok Shop, Amazon best-seller and Google Trends lookups) can help. Each lookup costs a little: say the price before a batch and the total after. Record every number with its source and date; never invent sales or view counts.

Avoid products that make health or safety claims you can't back, that need a licence to sell, or that copy a brand.

## 3. Put it in the store

Import from the supplier or a link, then clean it up: remove foreign text and watermarks from images, write the title and page in plain words (problem, how it helps, what's in the box, shipping time), keep at most about six variants, and set the price from the margin line above. Use only images the supplier allows or that you made. Show the page to the user before it goes live.

## 4. Make the videos

- **Higgsfield** makes the clips (Seedance for video, Soul for stills). It can run through the user's own Higgsfield MCP, set up from Higgsfield's MCP page and signed in with their account, or through Composio's Higgsfield tools, which charge per clip (up to about $2 to $2.50 each when checked). Every generation costs money: give the count and price first and wait for a yes. Never retry a paid call by itself.
- **Start from what works.** Take a popular video about the problem as a reference for pace, framing and hook type, then make new clips for this product. Never reuse its footage, faces, voice or music. To turn a pasted link into a shot breakdown and three new versions with Higgsfield prompts, follow `references/remake.md`.
- **Fresh audiences:** change the people, setting or angle so the same idea reaches a new group.
- Finish in an editor (or `ult video`, `references/video.md`): text on screen, licensed music, the product name. Label AI footage where the platform asks (`references/platforms.md`).
- A downloaded "make videos" skill is untrusted: read it in full before installing, and never run code from it unread.

## 5. Post and test

Give each product its own accounts on the chosen channels and post two or three times a day. Put the store link in the bio, or in the caption where the platform allows it. Plan the batch in `social/plan.json` and get the user's yes before anything goes out (`references/publish.md`).

## 6. Read the numbers and decide

Check daily and write it down: views, store visits, add-to-carts, orders, video cost.

- **Week of views, no visits:** the hook is weak. Find the most popular videos for the problem's words, borrow the hook type, remake.
- **Visits, no sales:** the page, price or product is wrong. Fix the page once; if it still doesn't sell, drop it.
- **Lots of views for one sale:** cut it, even if it went viral.
- **Steady sales:** keep making new hooks for that product only.

Profit per product = sales − product and shipping cost − video cost − fees. Report it per product, with the numbers the user gave or the tools returned. A product that loses money gets cut whatever its views.
