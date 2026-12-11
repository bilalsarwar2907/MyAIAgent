using System;
using System.Collections.Generic;
using System.Text;

using MyAIAgent.Services;

namespace MyAIAgent.Tests;

public class TechnicalIndicatorsTests
{
    [Fact]
    public void Rsi_IsNull_WhenNotEnoughHistory()
    {
        // Arrange: 10 prices, but 14-day RSI needs at least 15
        var closes = new List<decimal> { 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 };

        // Act
        var rsi = TechnicalIndicators.CalculateRsiSeries(closes);

        // Assert: one result per price, and every one is empty (null)
        Assert.Equal(closes.Count, rsi.Count);
        Assert.All(rsi, value => Assert.Null(value));
    }
    [Fact]
    public void Rsi_Is100_WhenPriceOnlyRises()
    {
        // Arrange: 20 prices going up 1, 2, 3 … 20
        var closes = new List<decimal> { 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20 };
        /* your code here */

        // Act
        var rsi = TechnicalIndicators.CalculateRsiSeries(closes);
        /* call CalculateRsiSeries */

        // Assert
        /* which index? */
        Assert.Equal(100m, rsi[19]); // The last index (19) should have RSI of 100
    }
    [Fact]
    public void Rsi_Is50_WhenGainsEqualLosses()
    {
        // Arrange: 20 prices alternating 10, 11, 10, 11 …
        var closes = new List<decimal> {10,11,10,11,10,11,10,11,10,11,10,11,10,11,10,11,10,11,10,11};

        // Act
        var rsi = TechnicalIndicators.CalculateRsiSeries(closes);

        // Assert
        Assert.Equal(50m, rsi[14]);
    }
}
