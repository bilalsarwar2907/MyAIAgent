using MyAIAgent.Services;

namespace MyAIAgent.Tests;

public class PositionSizerTests
{
    [Theory]
    //        maxLoss  entry   stop   expected shares
    [InlineData(200.0, 50.0, 48.0, 100)]   // 200 / 2 = 100
    [InlineData(200.0, 50.0, 47.0, 66)]   // 200 / 3 = 66.67 → round DOWN to 66
    [InlineData(50.0, 50.0, 40.0, 5)]   // 50 / 10 = 5
    [InlineData(10.0, 50.0, 30.0, 0)]   // 10 / 20 = 0.5 → 0 (too risky for this budget)
    public void Shares_AreRoundedDown(double maxLoss, double entry, double stop, int expected)
    {
        var shares = PositionSizer.Shares((decimal)maxLoss, (decimal)entry, (decimal)stop);

        Assert.Equal(expected, shares);
    }

    [Theory]
    [InlineData(50.0, 50.0)]   // stop equal to entry → would divide by zero
    [InlineData(50.0, 55.0)]   // stop above entry → not a valid long stop
    public void Throws_WhenStopIsNotBelowEntry(double entry, double stop)
    {
        Assert.Throws<ArgumentException>(() =>
            PositionSizer.Shares(200m, (decimal)entry, (decimal)stop));
    }

    [Fact]
    public void Throws_WhenMaxLossIsNotPositive()
    {
        Assert.Throws<ArgumentException>(() => PositionSizer.Shares(0m, 50m, 48m));
    }
}