using MyAIAgent.Services;

namespace MyAIAgent.Tests;

public class SignalClassifierTests
{
    [Theory]
    //          RSI    slope   expected
    [InlineData(25.0, 2.0, "Entry Signal")]   // oversold and turning up
    [InlineData(35.0, 2.0, "Experimental")]   // 30–40 and turning up
    [InlineData(25.0, -2.0, "Watching")]       // oversold but still falling
    [InlineData(35.0, -2.0, "Watching")]       // 30–40 but still falling
    [InlineData(55.0, 2.0, "No Setup")]       // not oversold
                                              // ── Boundaries: YOU decide the expected answer ──
    [InlineData(30.0, 2.0, "Experimental")]   // exactly 30 is NOT < 30 → Track B
    [InlineData(40.0, 2.0, "No Setup")]       // exactly 40 is NOT < 40 → no setup
    [InlineData(25.0, 0.0, "Watching")]       // slope 0 is NOT > 0 → not turning up yet
    public void Classify_ReturnsExpectedStatus(double rsi, double slope, string expected)
    {
        var result = SignalClassifier.Classify((decimal)rsi, (decimal)slope);

        Assert.Equal(expected, result);
    }

    [Fact]
    public void Classify_IsNoSetup_WhenRsiIsMissing()
    {
        Assert.Equal("No Setup", SignalClassifier.Classify(null, null));
    }
}