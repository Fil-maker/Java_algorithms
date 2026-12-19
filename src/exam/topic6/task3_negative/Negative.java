package exam.topic6.task3_negative;

import java.util.*;

public class Negative {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in).useLocale(Locale.US);
        int m = in.nextInt(), n = in.nextInt();

        for (int channel = 0; channel < 4; channel++) {
            for (int i = 0; i < m; i++) {
                for (int j = 0; j < n; j++) {
                    int value = in.nextInt();
                    if (channel < 3) value = 255 - value;
                    if (j > 0) System.out.print(" ");
                    System.out.print(value);
                }
                System.out.println();
            }
        }
    }
}
