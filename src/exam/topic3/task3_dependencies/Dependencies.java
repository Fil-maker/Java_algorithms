package exam.topic3.task3_dependencies;

import java.util.*;

public class Dependencies {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        int n = in.nextInt(), m = in.nextInt();
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i <= n; i++) graph.add(new ArrayList<>());
        int[] degree = new int[n + 1];
        for (int i = 0; i < m; i++) {
            int u = in.nextInt(), v = in.nextInt();
            graph.get(u).add(v);
            degree[v]++;
        }
        Queue<Integer> ready = new ArrayDeque<>();
        for (int i = 1; i <= n; i++) {
            if (degree[i] == 0) ready.add(i);
        }
        int done = 0;
        while (!ready.isEmpty()) {
            int u = ready.remove();
            done++;
            for (int v : graph.get(u)) {
                if (--degree[v] == 0) ready.add(v);
            }
        }
        System.out.println(done == n ? "YES" : "NO");
    }
}
