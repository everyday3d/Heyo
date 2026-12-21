# Heyo

<p align="center"><img src="docs/logo.png" alt="Heyo" width="200"></p>

A messenger for your whispers in WoW Forever. Each person gets their own chat, with bubbles, drafts, unread counts, stickers and quick replies. If the other player has Heyo too, you can see when they're typing, when they've read your message, and react to each other's messages.

Heyo is its own addon and needs nothing else. It is also built into [Forever Lazy](https://github.com/everyday3d/ForeverLazy) (on to start with, with an option to turn it off). If you have both, this separate Heyo runs.

## Using it

- Click the two-bubble button, or type `/heyo` or `/hey`. Drag the button to move it.
- New whispers land in the list on the left. A teal number is how many you haven't read. A gold "Draft" line is a reply you started and didn't send. A green dot means a friend is online.
- Type a name in the search box and press Enter to start a chat. `/heyo <name>` does the same.
- **All / Unread / Drafts** filter the list, and the **Folder** button cycles through Friends, Guild, Trade and Other.
- **Right-click a chat** to pin it, mute it, mark it unread, move it to a folder or forget it.
- **Open in own window** (right-click menu, or /heyo pop <name>) puts a chat in a small separate window. Up to three can be open, each with its own reply box, and **Dock** brings it back.
- **Pin**, **Mute** and **Find** (search inside the chat) are in the chat's top corner.
- Press Enter to send. The counter shows how much of the 255 limit you've used.
- A new whisper pops up in a small box next to the button. Click it to open the chat.

## In the chat

- Messages from one person in a row are grouped, with a time only on the last one. Day labels say Today, Yesterday or the date.
- Under your last message: **Sending...**, **Delivered**, **Read 4:52 PM**, or **Not delivered** if they're offline. If they're away or busy, the chat's top line says so.
- **Click a bubble** to react with a sticker or to **Reply** to it. A reply shows the message it answers above it.
- An item link shows a small card with its picture. Hover it for the tooltip.
- **:)** next to Send opens stickers, faces and the game's raid icons.

## More in the chat

Open **More** in the chat's top corner:

- **Share my location** sends where you are. The other player clicks "Show me on the map" and gets a waypoint (TomTom if they have it, otherwise the game's own map pin).
- **Share live location** (15 minutes, 1 hour or 8 hours) keeps your place moving on their map. They click the card (it says "Live location - follow") and their arrow follows you until you stop (**Stop live location**) or the time is up.
- **Send with effect** sends what you typed as **Slam**, **Loud**, **Gentle** or **Confetti**. You can also right-click **Send**. Their Heyo plays it on the bubble.
- **My photo** is the little picture next to your name in other people's Heyo: your class icon (the default), just your first letter, or a sticker. Turn photos off for yourself under Options > **Contact photos**.
- **Send in 10 minutes / 1 hour / 8 hours** holds what you typed and sends it later, even after a reload. **Cancel scheduled** drops them. A message that is more than an hour late is dropped instead of sent.
- **Shared items** lists the item links, places and stickers a chat has had.
- **Contact card** shows when you first wrote, how many messages, and lets you give the person a nickname only you see.
- Click a bubble and choose **Pin** to keep a message at the top of the chat. **Unsend** (your own, within two minutes) hides it on their side too if they have Heyo.
- Under the chat, up to three **suggested replies** fit what they just wrote ("inv pls?" offers an invite, "thanks" offers "No problem!"). Click one to put it in the box.
- **gg**, **grats**, **lol** and **<3** make stickers float up the window. Turn it off with `/heyo effects off`.

## Focus modes

The **Quiet** button in the title bar opens a list: Raiding, Away, Sleeping, Trading and Do not disturb. Each one mutes pop-ups and sounds. Raiding lets friends and guildmates through, Away lets friends through, Sleeping lets nobody through. Raiding, Away, Sleeping and Trading also answer for you, once to each person every ten minutes. `/heyo focus raiding` (or `away`, `sleeping`, `trading`, `dnd`, `off`) does the same.

## Group chats

Click **Group** in the list, give it a name and the names of the members. Everyone gets an invite. A group shows in the list like any chat. Strangers' invites wait until you type `/heyo join <name>`. Everyone in a group needs Heyo, because the messages travel as quiet addon messages. You can also use `/heyo group <name> <member> <member>...`. **More > Leave group** takes you out.

## Quick switch

`/heyo go` opens a small box: type a few letters, press Enter, you're in that chat. Bind a key to it (and to opening Heyo) in the game's key bindings under Heyo.

## Quick replies
Click a chip (`/omw`, `/price`, `/thanks`, `/loc`) to put the message in the box, or type a shortcut and press **Tab**. Blanks like `{name}` and `{zone}` are filled in for you. You still press Enter to send.

| Shortcut | Message |
| --- | --- |
| `/omw` | On my way, {name}! |
| `/sec` | Give me a minute, {name}. |
| `/busy` | I'm busy in {zone}. I'll whisper you later. |
| `/invite` | Level {level} {class} here. Can I get an invite? |
| `/price` | How much are you asking, {name}? |
| `/thanks` | Thanks, {name}! |
| `/loc` | I'm in {zone}. |

## Stickers

Type `:heart:`, `:smile:`, `:laugh:`, `:sad:`, `:wow:`, `:gg:` or `:plus:` (or pick one from the **:)** menu). People with Heyo see the picture. People without it see the word.

## Things that need both players to have Heyo

Heyo sends these as quiet addon messages. People without Heyo never see them, and nothing breaks.

- The "typing..." sign. Turn it off with `/heyo typing off`.
- Read receipts. Turn them off with `/heyo receipts off`.
- Reactions and quoted replies.
- Shared places, live locations and unsend.
- Message effects (Slam, Loud, Gentle, Confetti). The person without Heyo just reads the message.
- Your chosen contact photo.
- Group chats.

## Quiet times

The **Quiet** button in the title bar (or `/heyo dnd on`) is do not disturb: whispers still arrive and are counted, but there's no sound and no pop-up. It also switches on by itself in combat. To have it do the same in dungeons and raids, that's a setting in the saved data (`dndInstance`). Auto-reply, off by default, answers people while you're in a quiet time: `/heyo autoreply on`, or `/heyo autoreply <your words>`. Each person gets it once every ten minutes.

## Commands

- `/heyo` opens or closes the window.
- `/heyo <name>` starts or opens a chat.
- `/heyo dnd on|off`, `typing on|off`, `receipts on|off`, `sound on|off`, `banner on|off`, `effects on|off`.
- `/heyo focus <raiding|away|sleeping|trading|dnd|off>`, `/heyo go`, `/heyo pop <name>`, `/heyo group <name> <members>`, `/heyo join <name>`.
- `/heyo hide on|off` keeps whispers out of the game's chat. It's off by default, so nothing changes until you ask.
- `/heyo autoreply on|off|<words>`.
- `/heyo forget <name>` deletes a chat and its history.
- `/heyo debug` prints what you can paste into a bug report.

## Notes

History is kept on your computer, up to 200 messages per person. Nothing is sent anywhere except whispers you send and the quiet messages above.

License: GPL-3.0-or-later.
