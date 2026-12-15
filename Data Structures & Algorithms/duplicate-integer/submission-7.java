class Solution {
    public boolean hasDuplicate(int[] nums) {
        // if has duplicate, return true
        Set<Integer> seen = new HashSet<>();
        for (int num : nums) {
            if (seen.contains(num)) { return true; }
            seen.add(num);
        }
        return false;
    }
}