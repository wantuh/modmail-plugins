import os

import discord
from discord.ext import commands
from core import checks, utils
from core.models import PermissionLevel, getLogger

logger = getLogger(__name__)

BRAND = "Runr Cloud"

# Injected by runr-cloud-api into the container environment
NODE = (os.environ.get("RUNR_NODE") or "").strip()

# Optional overrides — set them in the hosting panel environment if desired
SUPPORT_INVITE = (os.environ.get("RUNR_SUPPORT_INVITE") or "https://discord.gg/wantuh").strip()
SUPPORT_EMAIL = (os.environ.get("RUNR_SUPPORT_EMAIL") or "contact@runr.cloud").strip()


class InfoForced(commands.Cog):
    """Replaces Modmail's default `about` command with Runr Cloud's version."""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="about", aliases=["info"])
    @checks.has_permissions(PermissionLevel.REGULAR)
    @utils.trigger_typing
    async def about(self, ctx):
        """Shows information about this bot and its hosting."""
        embed = discord.Embed(
            color=self.bot.main_color,
            timestamp=discord.utils.utcnow(),
        )
        embed.set_author(
            name=f"{BRAND} — Modmail",
            icon_url=self.bot.user.display_avatar.url,
        )
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)

        embed.description = (
            "This support bot is hosted and managed by **Runr Cloud**.\n"
            f"Want a Modmail bot of your own? Join {SUPPORT_INVITE} or email {SUPPORT_EMAIL}."
        )

        embed.add_field(name="Uptime", value=self.bot.uptime)
        embed.add_field(name="Latency", value=f"{self.bot.latency * 1000:.1f} ms")
        embed.add_field(name="Modmail Version", value=f"`{self.bot.version}`")
        embed.add_field(name="Hosting Node", value=f"`{NODE or 'not reported'}`")

        embed.add_field(
            name="About the bot",
            value=(
                "Open source Modmail — "
                "[khakers/OpenModmail](https://github.com/khakers/OpenModmail) "
                "(original by kyb3r & contributors)."
            ),
            inline=False,
        )

        footer = BRAND + (f" · node {NODE}" if NODE else "")
        embed.set_footer(text=footer)

        await ctx.send(embed=embed)


async def setup(bot):
    result = bot.remove_command("about")
    if result is None:
        logger.warning("No default 'about' command found to replace — registering ours anyway.")
    await bot.add_cog(InfoForced(bot))
