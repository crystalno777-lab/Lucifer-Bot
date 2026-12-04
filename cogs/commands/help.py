import discord
from discord.ext import commands

from core import Context
from core.Cog import Cog
from utils.config import OWNER_IDS, FOOTER_TEXT, BotName

COLOR = 0x5B1A8F

# category -> (emoji, short description)
CATEGORIES = {
    "Security": ("<:emoji_5:1578328071608737812>", "Automod • Antinuke • Antiraid"),
    "Moderation": ("<:emoji_4:1578327844772249632>", "Manage server moderation settings"),
    "Logging": ("<:emoji_7:1578328334499188868>", "Audit logs and server events"),
    "Utility": (":emoji_6:", "Server utility tools"),
    "Media": ("<:emoji_3:1578327788778291281>", "Media management"),
    "Features": ("<:emoji_2:1578327585732038716>", "Leveling • Welcomer • Tickets • Giveaways • Social Alerts • Invite Tracker • Sticky"),
    "Games": ("<:emoji_1:1578327416428830802>", "Entertainment modules"),
}

KEY_FEATURES = [
    "Antinuke", "Automod", "Antiraid", "Ticketing", "Welcomer", "Logging",
    "Reaction Roles", "Custom Role", "Giveaways", "Social Alerts",
    "Invite Tracker", "Leveling", "Applications", "Starboard", "Autorole",
    "Soundboard", "Sticky", "Automation",
]

# cog class name -> category (anything not listed falls back to Utility)
COG_CATEGORY = {}
for _cat, _cogs in {
    "Security": ["Antinuke", "Whitelist", "Unwhitelist", "Extraowner", "Automod", "Emergency",
                 "Nightmode", "Verification"],
    "Moderation": ["Moderation", "Ban", "Unban", "Mute", "Unmute", "Lock", "Unlock", "Hide", "Unhide",
                   "Kick", "Warn", "Role", "Message", "TopCheck", "Snipe", "Jail"],
    "Logging": ["Logging"],
    "Utility": ["General", "Extra", "afk", "Embed", "Steal", "Timer", "Stats", "Status", "QR",
                "TranslateCog", "calculator", "Ignore", "Voice", "Invcrole", "encryption"],
    "Media": ["Media", "ImageCommands", "Youtube", "Music", "FilterCog", "Nitro"],
    "Features": ["Leveling", "Welcomer", "TicketCog", "Giveaway", "NotifCommands", "Tracking",
                 "StickyMessage", "ReactionRoles", "Customrole", "AutoRole", "AutoReaction",
                 "AutoResponder", "Birthdays", "Counting", "JoinToCreate", "Booster", "VanityRoles",
                 "Messages", "FastGreet", "joindm", "Minecraft", "AI"],
    "Games": ["Games", "Fun", "Blackjack", "Slots"],
}.items():
    for _n in _cogs:
        COG_CATEGORY[_n] = _cat

# only shown to bot owners
OWNER_COGS = {"Owner", "Badges", "Global", "NoPrefix", "Blacklist", "Block", "StaffDMCog", "Help"}

PAGE_LIMIT = 3600


def _short(cmd: commands.Command) -> str:
    text = (cmd.short_doc or cmd.description or cmd.help or "No description").strip().split("\n")[0]
    return text if len(text) <= 70 else text[:67] + "..."


def _walk(cmd):
    yield cmd
    if isinstance(cmd, commands.Group):
        for sub in sorted(cmd.commands, key=lambda c: c.name):
            yield from _walk(sub)


class HelpView(discord.ui.View):
    def __init__(self, cog: "Help", ctx: Context):
        super().__init__(timeout=180)
        self.cog = cog
        self.ctx = ctx
        self.category = None
        self.pages: list[str] = []
        self.page = 0
        self.message = None
        self.add_item(ModuleSelect())
        self._sync_buttons()

    def _sync_buttons(self):
        multi = len(self.pages) > 1
        self.prev_btn.disabled = not multi
        self.next_btn.disabled = not multi
        self.home_btn.disabled = self.category is None

    def set_category(self, category: str):
        self.category = category
        self.pages = self.cog.build_pages(self.ctx, category)
        self.page = 0
        self._sync_buttons()

    def current_embed(self):
        if self.category is None:
            return self.cog.overview_embed(self.ctx)
        emoji, desc = CATEGORIES[self.category]
        e = discord.Embed(title=f"{emoji} {self.category}", description=self.pages[self.page], color=COLOR)
        e.set_author(name=f"{BotName} Help", icon_url=self.ctx.bot.user.display_avatar.url)
        e.set_footer(text=f"{FOOTER_TEXT} • Page {self.page + 1}/{len(self.pages)}")
        return e

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.ctx.author.id:
            await interaction.response.send_message(
                f"Ye menu tumhara nahi hai. `{self.ctx.clean_prefix}help` khud chalao.", ephemeral=True)
            return False
        return True

    @discord.ui.button(label="Prev", emoji="<:emoji_9:1578330238084063253>", style=discord.ButtonStyle.secondary, row=1)
    async def prev_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.page = (self.page - 1) % len(self.pages)
        await interaction.response.edit_message(embed=self.current_embed(), view=self)

    @discord.ui.button(label="Home", emoji="<:emoji_10:1578330253661700176>", style=discord.ButtonStyle.primary, row=1)
    async def home_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.category = None
        self.pages, self.page = [], 0
        self._sync_buttons()
        await interaction.response.edit_message(embed=self.current_embed(), view=self)

    @discord.ui.button(label="Next", emoji="<:emoji_8:1578330220493013032>", style=discord.ButtonStyle.secondary, row=1)
    async def next_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.page = (self.page + 1) % len(self.pages)
        await interaction.response.edit_message(embed=self.current_embed(), view=self)

    async def on_timeout(self):
        for item in self.children:
            item.disabled = True
        if self.message:
            try:
                await self.message.edit(view=self)
            except discord.HTTPException:
                pass


class ModuleSelect(discord.ui.Select):
    def __init__(self):
        options = [discord.SelectOption(label=n, description=d[:100], emoji=e, value=n)
                   for n, (e, d) in CATEGORIES.items()]
        super().__init__(placeholder="Select a module to configure", options=options, row=0)

    async def callback(self, interaction: discord.Interaction):
        view: HelpView = self.view
        view.set_category(self.values[0])
        await interaction.response.edit_message(embed=view.current_embed(), view=view)


class Help(Cog):
    """Lucifer help menu"""

    def __init__(self, client):
        self.client = client
        client.help_command = None

    # ---------- data helpers ----------
    def _is_owner(self, ctx) -> bool:
        return ctx.author.id in OWNER_IDS

    def visible_cogs(self, ctx):
        """{category: [(cog, [commands])]} for commands that are not hidden."""
        data = {c: [] for c in CATEGORIES}
        for name, cog in sorted(self.client.cogs.items()):
            if name in OWNER_COGS and not self._is_owner(ctx):
                continue
            cmds = [c for c in cog.get_commands() if not c.hidden]
            # skip internal placeholder groups like "__Name__"
            cmds = [c for c in cmds if not c.name.startswith("_")]
            if not cmds:
                continue
            cat = COG_CATEGORY.get(name, "Utility")
            data[cat].append((cog, cmds))
        return data

    def count_all(self, ctx):
        cogs = cmds = 0
        for items in self.visible_cogs(ctx).values():
            for cog, cl in items:
                cogs += 1
                cmds += sum(1 for c in cl for _ in _walk(c))
        return cogs, cmds

    def build_pages(self, ctx, category: str) -> list[str]:
        p = ctx.clean_prefix
        blocks = []
        for cog, cmds in self.visible_cogs(ctx)[category]:
            lines = [f"**{cog.qualified_name}**"]
            for c in cmds:
                for sub in _walk(c):
                    lines.append(f"`{p}{sub.qualified_name}` - {_short(sub)}")
            blocks.append("\n".join(lines))
        if not blocks:
            return ["Is category me abhi koi command nahi hai."]
        pages, cur = [], ""
        for b in blocks:
            if len(b) > PAGE_LIMIT:  # very large cog: split by lines
                for line in b.split("\n"):
                    if len(cur) + len(line) + 1 > PAGE_LIMIT:
                        pages.append(cur); cur = ""
                    cur += line + "\n"
                cur += "\n"
                continue
            if len(cur) + len(b) + 2 > PAGE_LIMIT:
                pages.append(cur); cur = ""
            cur += b + "\n\n"
        if cur.strip():
            pages.append(cur)
        return [pg.strip() for pg in pages]

    def overview_embed(self, ctx) -> discord.Embed:
        cogs, cmds = self.count_all(ctx)
        e = discord.Embed(title=f"{BotName} Help",
                          description="Browse all available commands and modules.", color=COLOR)
        e.set_author(name=BotName, icon_url=self.client.user.display_avatar.url)
        e.add_field(name="System Overview",
                    value=f"• **Prefix:** `{ctx.clean_prefix}`\n• **Modules:** {cogs}\n• **Commands:** `{cmds}`",
                    inline=False)
        e.add_field(name="Key Features", value=" • ".join(f"`{f}`" for f in KEY_FEATURES) + " and more.",
                    inline=False)
        e.add_field(name="Categories", value=" • ".join(f"`{c}`" for c in CATEGORIES), inline=False)
        e.add_field(name="\u200b",
                    value=f"Use `{ctx.clean_prefix}help <command/category>` for detailed help.", inline=False)
        e.set_footer(text=FOOTER_TEXT)
        return e

    # ---------- command ----------
    @commands.command(name="help", aliases=["h"], help="Show the help menu")
    async def help(self, ctx: Context, *, query: str = None):
        if query:
            cat = next((c for c in CATEGORIES if c.lower() == query.lower()), None)
            if cat:
                view = HelpView(self, ctx)
                view.set_category(cat)
                view.message = await ctx.send(embed=view.current_embed(), view=view)
                return
            cmd = self.client.get_command(query.lower())
            if cmd:
                e = discord.Embed(title=f"{ctx.clean_prefix}{cmd.qualified_name}",
                                  description=cmd.help or cmd.description or "No description", color=COLOR)
                e.add_field(name="Usage", value=f"`{ctx.clean_prefix}{cmd.qualified_name} {cmd.signature}`".replace(" `", "`"),
                            inline=False)
                if cmd.aliases:
                    e.add_field(name="Aliases", value=", ".join(f"`{a}`" for a in cmd.aliases), inline=False)
                if isinstance(cmd, commands.Group):
                    e.add_field(name="Subcommands",
                                value="\n".join(f"`{s.qualified_name}` - {_short(s)}" for s in cmd.commands)[:1024],
                                inline=False)
                e.set_footer(text=FOOTER_TEXT)
                return await ctx.send(embed=e)
            e = discord.Embed(title="Not found", description=f"`{query}` naam ka command ya category nahi mila.",
                              color=COLOR)
            e.set_footer(text=FOOTER_TEXT)
            return await ctx.send(embed=e)

        view = HelpView(self, ctx)
        view.message = await ctx.send(embed=view.current_embed(), view=view)


async def setup(bot):
    await bot.add_cog(Help(bot))
