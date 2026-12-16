class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        // min-heap of [num, count]
        // min-heap -> if curr>peek(), add to heap
        //             if curr<peek(), remove
        // if size > k -> poll() then add
        // track num->count
        Map<Integer, Integer> numToCount = new HashMap<>();
        for (int n : nums) { // count the numbers
            numToCount.merge(n, 1, Integer::sum);
        }
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[1]-b[1]); // prioritize count (lesser count comes first, bigger comes last -> min-heap)
        for (Map.Entry<Integer, Integer> entry : numToCount.entrySet()) {
            pq.offer(new int[]{ entry.getKey(), entry.getValue() });
            if (pq.size() > k) { pq.poll(); }
        }
        int[] res = new int[k];
        for (int i=0; i<k; i++) {
            res[i] = pq.poll()[0];
        }
        return res;
    }
}
