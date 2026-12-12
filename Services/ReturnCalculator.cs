namespace MyAIAgent.Services
{
    /// <summary>One place for the "% return" formula used by the paper portfolio.</summary>
    public static class ReturnCalculator
    {
        /// <summary>% change from entry to exit, rounded to 2 decimals. 100 → 110 = 10.00</summary>
        public static decimal PercentReturn(decimal entryPrice, decimal exitPrice) =>
            Math.Round(((exitPrice - entryPrice) / entryPrice) * 100, 2);
    }
}