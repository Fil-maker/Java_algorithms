package exam.topic6.task1_luminance;

import java.util.*;

public class Luminance {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in).useLocale(Locale.US);
        int m = in.nextInt(), n = in.nextInt();
        int[][] r = new int[m][n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) r[i][j] = in.nextInt();
        }
        int[][] g = new int[m][n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) g[i][j] = in.nextInt();
        }
        int[][] b = new int[m][n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) b[i][j] = in.nextInt();
        }

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                double y = 0.299 * r[i][j] + 0.587 * g[i][j] + 0.114 * b[i][j];
                if (j > 0) System.out.print(" ");
                System.out.print(y);
            }
            System.out.println();
        }
    }
}
