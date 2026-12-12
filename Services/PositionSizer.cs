namespace MyAIAgent.Services
{
    /// <summary>
    /// How many shares to buy so a stop-loss hit loses about the planned amount.
    /// Long positions only: shares = maxLoss ÷ (entry − stop), rounded DOWN.
    /// Note: a stop does not guarantee the exit price — gaps can lose more.
    /// </summary>
    public static class PositionSizer
    {
        public static int Shares(decimal maxLoss, decimal entryPrice, decimal stopPrice)
        {
            if (maxLoss <= 0)
                throw new ArgumentException("Maximum loss must be greater than 0.", nameof(maxLoss));

            if (stopPrice >= entryPrice)
                throw new ArgumentException("For a long position the stop must be below the entry price.", nameof(stopPrice));

            decimal riskPerShare = entryPrice - stopPrice;

            return (int)Math.Floor(maxLoss / riskPerShare);
        }
    }
}