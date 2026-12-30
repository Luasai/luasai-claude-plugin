# Luasai

Luasai helps software companies find channel partners for the accounts they want to reach. This plugin connects Claude to Luasai and adds a skill for working through a whole account list.

## What you can ask

- Show me around Luasai.
- Which partners work with an account I'm targeting?
- Which accounts does this partner work with?
- Which partners work with an ISV?
- Find partners for every account in this list.
- Which of our deals with Luasai are due to close this month?

Partners and deals appear on a card where your Claude app supports it, and as text where it doesn't. If a name could be more than one company, Luasai shows the options and you choose. A suggested partner is always labelled as a suggestion.

## Install

In Claude Code:

```text
/plugin install luasai --marketplace Luasai/luasai-claude-plugin
```

## Before you start

You need an account in a Luasai company workspace. The first time Claude uses Luasai, it asks you to sign in with your work email. Luasai never asks for a key or token.

## What it does with your data

- It connects to one server, `https://mcp.luasai.app/mcp`, run by Luasai. It runs no code on your computer.
- It only reads. It can't change a deal or contact anyone.
- Luasai receives what Claude sends to look something up, such as company names, websites and countries. Your files stay in Claude.
- You see your own company's deals only. Partners and accounts come from the Luasai network.

Read the [privacy notice](https://platform.luasai.app/legal/self-service-privacy-notice.txt) and [terms](https://platform.luasai.app/legal/self-service-platform-terms.txt).

## Help

Read the [connector guide](https://docs.luasai.app/docs/#/claude-connector) or email [support@luasai.com](mailto:support@luasai.com). Never send a password or sign-in code.

Report a security problem as described in [SECURITY.md](SECURITY.md).
