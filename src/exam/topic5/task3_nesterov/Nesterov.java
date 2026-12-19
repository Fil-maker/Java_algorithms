package exam.topic5.task3_nesterov;

import java.util.*;

public class Nesterov {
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
        double beta = in.nextDouble();
        double[] p = new double[n];
        for (int i = 0; i < n; i++) p[i] = in.nextDouble();
        double[] v = new double[n];
        for (int i = 0; i < n; i++) v[i] = in.nextDouble();

        for (int i = 0; i < n; i++) {
            double q = p[i] - eta * beta * v[i];
            double g = 2 * q;
            v[i] = beta * v[i] + g;
            p[i] -= eta * v[i];
        }

        printVector(p);
        printVector(v);
    }
}
