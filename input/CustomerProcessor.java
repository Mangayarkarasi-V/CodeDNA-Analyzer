public class CustomerProcessor {

    public static void main(String[] args) {
        int customerId = 10001;
        String customerName;
        double balance;
        String status;

        if (customerId == 10001) {
            customerName = "John Doe";
            balance = 15000.50;
        } else {
            customerName = "Unknown";
            balance = 0;
        }

        if (balance > 10000) {
            status = "Premium";
        } else {
            status = "Standard";
        }

        System.out.println("Customer Name: " + customerName);
        System.out.println("Balance: " + balance);
        System.out.println("Status: " + status);
    }
}