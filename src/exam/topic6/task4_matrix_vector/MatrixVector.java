package exam.topic6.task4_matrix_vector;

import java.util.*;

public class MatrixVector {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in).useLocale(Locale.US);
        int m = in.nextInt(), n = in.nextInt();
        long[][] a = new long[m][n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) a[i][j] = in.nextInt();
        }
        long[] x = new long[n];
        for (int j = 0; j < n; j++) x[j] = in.nextInt();

        for (int i = 0; i < m; i++) {
            long sum = 0;
            for (int j = 0; j < n; j++) sum += a[i][j] * x[j];
            if (i > 0) System.out.print(" ");
            System.out.print(sum);
        }
        System.out.println();
    }
}
