package exam.topic5.task4_rmsprop;

import java.util.*;

public class RmsProp {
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
        double rho = in.nextDouble();
        double epsilon = in.nextDouble();
        double[] p = new double[n];
        for (int i = 0; i < n; i++) p[i] = in.nextDouble();
        double[] g = new double[n];
        for (int i = 0; i < n; i++) g[i] = in.nextDouble();
        double[] s = new double[n];
        for (int i = 0; i < n; i++) s[i] = in.nextDouble();

        for (int i = 0; i < n; i++) {
            s[i] = rho * s[i] + (1 - rho) * g[i] * g[i];
            p[i] -= eta * g[i] / (Math.sqrt(s[i]) + epsilon);
        }

        printVector(p);
        printVector(s);
    }
}
