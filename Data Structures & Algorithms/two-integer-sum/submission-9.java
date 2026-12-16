class Solution {
    public int[] twoSum(int[] nums, int target) {
        // diff = target - curr
        // b = target - a
        // a + b = target
        int len = nums.length;
        Map<Integer, Integer> seenDiffs = new HashMap<>();
        for (int i=0; i<len; i++) {
            int curr = nums[i];
            int diff = target - curr;
            if (seenDiffs.containsKey(diff)) { 
                return new int[]{ seenDiffs.get(diff), i }; 
            }
            seenDiffs.put(curr, i);
        }
        return new int[]{};
    }
}
