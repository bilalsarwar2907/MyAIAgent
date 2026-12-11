using Microsoft.Extensions.Options;
using MyAIAgent.Configuration;

namespace MyAIAgent.Endpoints
{
    /// <summary>
    /// Freshness of the daily agent's report (written by daily_agent.py at 09:15
    /// on weekdays). Lets the UI show "Data as of ..." and warn when the agent
    /// has silently stopped running.
    /// </summary>
    public static class AgentStatusEndpoints
    {
        // Normal gap is ~24 h. Allow 2 h slack, and cover the weekend
        // (Friday 09:15 -> Monday 09:15 = 72 h).
        private const double WeekdayMaxAgeHours = 26;
        private const double WeekendMaxAgeHours = 74;

        public static void MapAgentStatusEndpoints(this WebApplication app)
        {
            app.MapGet("/api/agent/status", (IOptions<TradingOptions> options) =>
            {
                var path = options.Value.PortfolioReportPath;

                if (string.IsNullOrWhiteSpace(path) || !File.Exists(path))
                    return Results.Ok(new
                    {
                        state = "missing",
                        lastRunLocal = (DateTime?)null,
                        ageHours = (double?)null,
                        maxAgeHours = (double?)null
                    });

                var lastRun = File.GetLastWriteTime(path);
                var now = DateTime.Now;
                var ageHours = (now - lastRun).TotalHours;
                var maxAge = IsWeekendGap(now) ? WeekendMaxAgeHours : WeekdayMaxAgeHours;

                return Results.Ok(new
                {
                    state = ageHours <= maxAge ? "fresh" : "stale",
                    lastRunLocal = (DateTime?)lastRun,
                    ageHours = (double?)Math.Round(ageHours, 1),
                    maxAgeHours = (double?)maxAge
                });
            });
        }

        // Saturday, Sunday, or Monday before the 09:15 run -> last run was Friday.
        private static bool IsWeekendGap(DateTime now) =>
            now.DayOfWeek == DayOfWeek.Saturday ||
            now.DayOfWeek == DayOfWeek.Sunday ||
            (now.DayOfWeek == DayOfWeek.Monday && now.TimeOfDay < new TimeSpan(10, 0, 0));
    }
}
