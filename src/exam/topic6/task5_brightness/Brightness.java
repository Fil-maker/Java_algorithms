package exam.topic6.task5_brightness;

import java.util.*;

public class Brightness {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in).useLocale(Locale.US);
        int m = in.nextInt(), n = in.nextInt(), delta = in.nextInt();

        for (int channel = 0; channel < 3; channel++) {
            for (int i = 0; i < m; i++) {
                for (int j = 0; j < n; j++) {
                    int value = in.nextInt();
                    value = Math.max(0, Math.min(255, value + delta));
                    if (j > 0) System.out.print(" ");
                    System.out.print(value);
                }
                System.out.println();
            }
        }
    }
}
