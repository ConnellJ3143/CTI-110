import java.util.Scanner;

public class MethodFunctionFinal_Connelly {

    public static void main(String[] args) {
        Scanner keyboard = new Scanner(System.in);

        displayInfo();

        int itemCount = getItemCount(keyboard);
        double subtotal = getItemPrices(keyboard, itemCount);
        double salesTax = getSalesTax(subtotal);
        double totalOwed = getTotalOwed(subtotal, salesTax);

        displayValues(itemCount, subtotal, salesTax, totalOwed);

        keyboard.close();
    }

    public static void displayInfo() {
        System.out.println("Javion Connelly");
        System.out.println("2026 Fall CIS 115 Final Exam");
        System.out.println("I did not use AI to help me with this final");
        System.out.println("I used only concepts covered in class");
        System.out.println();
    }

    public static int getItemCount(Scanner keyboard) {
        System.out.print("Enter the number of items purchased: ");
        int itemCount = keyboard.nextInt();
        return itemCount;
    }

    public static double getItemPrices(Scanner keyboard, int itemCount) {
        double totalCost = 0;

        for (int itemNumber = 1; itemNumber <= itemCount; itemNumber++) {
            System.out.print("Enter the price of item " + itemNumber + ": ");
            double itemPrice = keyboard.nextDouble();

            while (itemPrice < 0) {
                System.out.println("The price is incorrect. Price cannot be below 0.");
                System.out.print("Re-enter the price of item " + itemNumber + ": ");
                itemPrice = keyboard.nextDouble();
            }

            totalCost += itemPrice;
        }

        return totalCost;
    }

    public static double getSalesTax(double totalCost) {
        final double SALES_TAX_RATE = 0.07;
        double salesTax = totalCost * SALES_TAX_RATE;
        return salesTax;
    }

    public static double getTotalOwed(double totalCost, double salesTax) {
        double totalOwed = totalCost + salesTax;
        return totalOwed;
    }

    public static void displayValues(int itemCount, double subtotal,
                                     double salesTax, double totalOwed) {
        System.out.println();
        System.out.println("Number of Items: " + itemCount);
        System.out.printf("Subtotal: $%.2f%n", subtotal);
        System.out.printf("Tax Due: $%.2f%n", salesTax);
        System.out.printf("Total Owed: $%.2f%n", totalOwed);
    }
}
