package exam.topic6.task2_matrix_product;

import java.util.*;

public class MatrixProduct {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in).useLocale(Locale.US);
        int m = in.nextInt(), k = in.nextInt(), n = in.nextInt();
        long[][] a = new long[m][k];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < k; j++) a[i][j] = in.nextInt();
        }
        long[][] b = new long[k][n];
        for (int i = 0; i < k; i++) {
            for (int j = 0; j < n; j++) b[i][j] = in.nextInt();
        }

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                long sum = 0;
                for (int r = 0; r < k; r++) sum += a[i][r] * b[r][j];
                if (j > 0) System.out.print(" ");
                System.out.print(sum);
            }
            System.out.println();
        }
    }
}
