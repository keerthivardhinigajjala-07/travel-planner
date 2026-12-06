public class CurrencyConverter {
    private double rate;
    public CurrencyConverter(double rate) { this.rate = rate; }
    public double getRate() { return rate; }
    public void setRate(double rate) { this.rate = rate; }
    public double convert(double amount) { return amount * rate; }
}