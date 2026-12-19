package exam.topic5.task1_sgd;

import java.util.*;

public class Sgd {
    private static void printVector(double[] a) {
        for (int i = 0; i < a.length; i++) {
            if (i > 0) System.out.print(" ");
            System.out.print(a[i]);
        }
        System.out.println();
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in).useLocale(Locale.US);
        int n = 2;
        double eta = in.nextDouble();
        double[] p = new double[n];
        for (int i = 0; i < n; i++) p[i] = in.nextDouble();

        p[0] -= eta * 200 * p[0];
        p[1] -= eta * 2 * p[1];

        printVector(p);
    }
}
