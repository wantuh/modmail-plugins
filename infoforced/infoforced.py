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
SUPPORT_EMAIL = (os.environ.get("RUNR_SUPPORT_EMAIL") or "contact@runrcloud.com").strip()


class InfoForced(commands.Cog):
    """Replaces Modmail's default `about` command with Runr Cloud's version."""

    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="about", aliases=["info"])
    @checks.has_permissions(PermissionLevel.REGULAR)
    @utils.trigger_typing
    async def about(self, ctx):
        """Shows information about this bot."""
        embed = discord.Embed(color=self.bot.main_color, timestamp=discord.utils.utcnow())
        embed.set_author(
            name="Modmail - Information",
            icon_url=self.bot.user.display_avatar.url,
        )
        embed.set_thumbnail(url=self.bot.user.display_avatar.url)

        desc = "This is an open source Discord bot that serves as a means for "
        desc += "members to easily receive support by administrators. "
        embed.description = desc

        embed.add_field(name="Uptime", value=self.bot.uptime)
        embed.add_field(name="Latency", value=f"{self.bot.latency * 1000:.2f} ms")
        embed.add_field(name="Version", value=f"`{self.bot.version}`")
        embed.add_field(name="Authors", value="`kyb3r`, `Taki`, `fourjr`")
        embed.add_field(name="Hosting Method", value="`Runr Cloud`")
        embed.add_field(name="Hosting Node", value=f"`{NODE or 'not reported'}`")

        embed.add_field(
            name="Runr Cloud Hosting",
            value=f"Runr Cloud is a hosting service for Discord Modmail bots, ran by <@561312593155981323>, "
            f"if you wish to have a Modmail bot of your own please join {SUPPORT_INVITE} or email "
            f"{SUPPORT_EMAIL} for any support or questions.",
            inline=False,
        )

        embed.add_field(
            name="Modmail",
            value="Open source bot on [GitHub](https://github.com/khakers/OpenModmail/), stable version "
            "by <@184473972446986240> (khakers)",
            inline=False,
        )

        footer = BRAND + (f" · node {NODE}" if NODE else "")
        embed.set_footer(text=footer)
        await ctx.send(embed=embed)


async def setup(bot):
    result = bot.remove_command("about")
    if result is None:
        logger.error("Failed to remove 'about' command. Something has probably gone wrong.")
    await bot.add_cog(InfoForced(bot))
