import importlib
import traceback
from colorama import Fore, Style, init

init(autoreset=True)

# (module inside cogs/, class name). Har cog alag load hota hai: kisi ek ki dependency
# missing ho to sirf wahi cog skip hota hai, baaki bot chalta rehta hai.
COGS = [
    ("commands.help", "Help"),
    ("commands.general", "General"),
    ("commands.music", "Music"),
    ("commands.automod", "Automod"),
    ("commands.welcome", "Welcomer"),
    ("commands.fun", "Fun"),
    ("commands.tracking", "Tracking"),
    ("commands.Games", "Games"),
    ("commands.extra", "Extra"),
    ("commands.voice", "Voice"),
    ("commands.owner", "Owner"),
    ("commands.customrole", "Customrole"),
    ("commands.afk", "afk"),
    ("commands.Embed", "Embed"),
    ("commands.Media", "Media"),
    ("commands.ignore", "Ignore"),
    ("commands.Invc", "Invcrole"),
    ("commands.giveaway", "Giveaway"),
    ("commands.steal", "Steal"),
    ("commands.booster", "Booster"),
    ("commands.timer", "Timer"),
    ("commands.blacklist", "Blacklist"),
    ("commands.block", "Block"),
    ("commands.nightmode", "Nightmode"),
    ("commands.owner", "Badges"),
    ("commands.antinuke", "Antinuke"),
    ("commands.anti_wl", "Whitelist"),
    ("commands.anti_unwl", "Unwhitelist"),
    ("commands.extraown", "Extraowner"),
    ("commands.slots", "Slots"),
    ("commands.blackjack", "Blackjack"),
    ("commands.stats", "Stats"),
    ("commands.emergency", "Emergency"),
    ("commands.status", "Status"),
    ("commands.np", "NoPrefix"),
    ("commands.filters", "FilterCog"),
    ("commands.owner2", "Global"),
    ("commands.ticket", "TicketCog"),
    ("commands.logging", "Logging"),
    ("commands.qr", "QR"),
    ("commands.vanityroles", "VanityRoles"),
    ("commands.reactionroles", "ReactionRoles"),
    ("commands.messages", "Messages"),
    ("commands.translate", "TranslateCog"),
    ("commands.fastgreet", "FastGreet"),
    ("commands.jail", "Jail"),
    ("commands.j2c", "JoinToCreate"),
    ("commands.ai", "AI"),
    ("commands.dms", "StaffDMCog"),
    ("commands.leveling", "Leveling"),
    ("commands.stickymessage", "StickyMessage"),
    ("commands.verification", "Verification"),
    ("commands.minecraft", "Minecraft"),
    ("commands.encryption", "encryption"),
    ("commands.calc", "calculator"),
    ("commands.joindm", "joindm"),
    ("commands.Birthday", "Birthdays"),
    ("commands.nitro", "Nitro"),
    ("commands.image", "ImageCommands"),
    ("commands.youtube", "Youtube"),
    ("commands.counting", "Counting"),
    ("events.on_guild", "Guild"),
    ("events.Errors", "Errors"),
    ("events.autorole", "Autorole2"),
    ("events.auto", "Autorole"),
    ("events.greet2", "greet"),
    ("commands.autoresponder", "AutoResponder"),
    ("events.mention", "Mention"),
    ("commands.autorole", "AutoRole"),
    ("events.react", "React"),
    ("commands.autoreact", "AutoReaction"),
    ("events.autoreact", "AutoReactListener"),
    ("commands.notify", "NotifCommands"),
    ("events.stickymessage", "StickyMessageListener"),
    ("events.ai", "AIResponses"),
    ("antinuke.anti_member_update", "AntiMemberUpdate"),
    ("antinuke.antiban", "AntiBan"),
    ("antinuke.antibotadd", "AntiBotAdd"),
    ("antinuke.antichcr", "AntiChannelCreate"),
    ("antinuke.antichdl", "AntiChannelDelete"),
    ("antinuke.antichup", "AntiChannelUpdate"),
    ("antinuke.antieveryone", "AntiEveryone"),
    ("antinuke.antiguild", "AntiGuildUpdate"),
    ("antinuke.antiIntegration", "AntiIntegration"),
    ("antinuke.antikick", "AntiKick"),
    ("antinuke.antiprune", "AntiPrune"),
    ("antinuke.antirlcr", "AntiRoleCreate"),
    ("antinuke.antirldl", "AntiRoleDelete"),
    ("antinuke.antirlup", "AntiRoleUpdate"),
    ("antinuke.antiwebhook", "AntiWebhookUpdate"),
    ("antinuke.antiwebhookcr", "AntiWebhookCreate"),
    ("antinuke.antiwebhookdl", "AntiWebhookDelete"),
    ("automod.antispam", "AntiSpam"),
    ("automod.anticaps", "AntiCaps"),
    ("automod.anti_invites", "AntiInvite"),
    ("automod.antilink", "AntiLink"),
    ("automod.anti_mass_mention", "AntiMassMention"),
    ("automod.anti_emoji_spam", "AntiEmojiSpam"),
    ("moderation.ban", "Ban"),
    ("moderation.unban", "Unban"),
    ("moderation.timeout", "Mute"),
    ("moderation.unmute", "Unmute"),
    ("moderation.lock", "Lock"),
    ("moderation.unlock", "Unlock"),
    ("moderation.hide", "Hide"),
    ("moderation.unhide", "Unhide"),
    ("moderation.kick", "Kick"),
    ("moderation.warn", "Warn"),
    ("moderation.role", "Role"),
    ("moderation.message", "Message"),
    ("moderation.moderation", "Moderation"),
    ("moderation.topcheck", "TopCheck"),
    ("moderation.snipe", "Snipe")
]


async def setup(bot):
    ok, failed = 0, []
    for mod, cls in COGS:
        try:
            module = importlib.import_module(f"cogs.{mod}")
            await bot.add_cog(getattr(module, cls)(bot))
            ok += 1
        except Exception as e:
            failed.append(cls)
            print(Fore.YELLOW + f"[cog skipped] {cls} ({mod}): {type(e).__name__}: {e}")
            if cls == "Help":
                traceback.print_exc()
    print(Fore.RED + Style.BRIGHT + f"Loaded {ok} cogs, skipped {len(failed)}.")
    if failed:
        print(Fore.YELLOW + "Skipped: " + ", ".join(failed))
