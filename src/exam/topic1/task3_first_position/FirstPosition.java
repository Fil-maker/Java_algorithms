package exam.topic1.task3_first_position;

import java.util.*;

public class FirstPosition {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int n = in.nextInt(), x = in.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = in.nextInt();
        int left = 0, right = n;
        while (left < right) {
            int mid = (left + right) / 2;
            if (a[mid] < x) left = mid + 1;
            else right = mid;
        }
        System.out.println(left < n && a[left] == x ? left + 1 : -1);
    }
}
