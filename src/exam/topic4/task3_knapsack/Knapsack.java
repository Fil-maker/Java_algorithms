package exam.topic4.task3_knapsack;

import java.util.*;

public class Knapsack {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int n = in.nextInt(), capacity = in.nextInt();
        int[] dp = new int[capacity + 1];
        for (int i = 0; i < n; i++) {
            int w = in.nextInt(), v = in.nextInt();
            for (int j = capacity; j >= w; j--) {
                dp[j] = Math.max(dp[j], dp[j - w] + v);
            }
        }
        System.out.println(dp[capacity]);
    }
}
