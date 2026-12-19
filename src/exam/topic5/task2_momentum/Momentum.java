package exam.topic5.task2_momentum;

import java.util.*;

public class Momentum {
    private static void printVector(double[] a) {
        for (int i = 0; i < a.length; i++) {
            if (i > 0) System.out.print(" ");
            System.out.print(a[i]);
        }
        System.out.println();
    }

    public static void main(String[] args) {
        Scanner in = new Scanner(System.in).useLocale(Locale.US);
        int n = in.nextInt();
        double eta = in.nextDouble();
        double beta = in.nextDouble();
        double[] p = new double[n];
        for (int i = 0; i < n; i++) p[i] = in.nextDouble();
        double[] g = new double[n];
        for (int i = 0; i < n; i++) g[i] = in.nextDouble();
        double[] v = new double[n];
        for (int i = 0; i < n; i++) v[i] = in.nextDouble();

        for (int i = 0; i < n; i++) {
            v[i] = beta * v[i] + g[i];
            p[i] -= eta * v[i];
        }

        printVector(p);
        printVector(v);
    }
}
