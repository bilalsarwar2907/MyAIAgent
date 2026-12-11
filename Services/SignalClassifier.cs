namespace MyAIAgent.Services
{
    /// <summary>
    /// The 4-state screener rule (Frozen Rulebook v1.0). Pure logic, no data access,
    /// so it can be unit-tested.
    ///   Entry Signal — RSI &lt; 30 AND slope up   → Track A (validated baseline)
    ///   Experimental — RSI 30–40 AND slope up  → Track B (separate experiment)
    ///   Watching     — RSI &lt; 40 AND slope down → monitor, no action
    ///   No Setup     — RSI ≥ 40 (or no data)   → nothing to do
    /// </summary>
    public static class SignalClassifier
    {
        public static string Classify(decimal? currentRsi, decimal? rsiSlope)
        {
            string signalStatus = "No Setup";

            if (currentRsi.HasValue && currentRsi < 40)
            {
                if (rsiSlope.HasValue && rsiSlope > 0)
                    signalStatus = currentRsi < 30 ? "Entry Signal" : "Experimental";
                else
                    signalStatus = "Watching";
            }

            return signalStatus;
        }
    }
}