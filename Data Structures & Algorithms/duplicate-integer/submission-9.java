class Solution {
    public boolean hasDuplicate(int[] nums) {
        // if has duplicate, return true
        return Arrays.stream(nums).distinct().count() < nums.length;
    }
}