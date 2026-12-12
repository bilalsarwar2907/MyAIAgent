using MyAIAgent.Services;

namespace MyAIAgent.Tests;

public class ReturnCalculatorTests
{
    [Theory]
    //          entry    exit    expected %
    [InlineData(100.0, 110.0, 10.00)]   // gain
    [InlineData(100.0, 90.0, -10.00)]   // loss
    [InlineData(100.0, 100.0, 0.00)]   // no change
    [InlineData(3.0, 4.0, 33.33)]   // rounding to 2 decimals
    public void PercentReturn_IsCorrect(double entry, double exit, double expected)
    {
        var result = ReturnCalculator.PercentReturn((decimal)entry, (decimal)exit);

        Assert.Equal((decimal)expected, result);
    }
}
