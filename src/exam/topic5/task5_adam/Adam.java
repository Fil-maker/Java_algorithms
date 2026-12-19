package exam.topic5.task5_adam;

import java.util.*;

public class Adam {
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
        int t = in.nextInt();
        double eta = in.nextDouble();
        double beta1 = in.nextDouble();
        double beta2 = in.nextDouble();
        double epsilon = in.nextDouble();
        double[] p = new double[n];
        for (int i = 0; i < n; i++) p[i] = in.nextDouble();
        double[] g = new double[n];
        for (int i = 0; i < n; i++) g[i] = in.nextDouble();
        double[] m = new double[n];
        for (int i = 0; i < n; i++) m[i] = in.nextDouble();
        double[] v = new double[n];
        for (int i = 0; i < n; i++) v[i] = in.nextDouble();

        for (int i = 0; i < n; i++) {
            m[i] = beta1 * m[i] + (1 - beta1) * g[i];
            v[i] = beta2 * v[i] + (1 - beta2) * g[i] * g[i];
            double mHat = m[i] / (1 - Math.pow(beta1, t));
            double vHat = v[i] / (1 - Math.pow(beta2, t));
            p[i] -= eta * mHat / (Math.sqrt(vHat) + epsilon);
        }

        printVector(p);
        printVector(m);
        printVector(v);
    }
}
