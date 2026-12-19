class Solution {
public:
    int numIdenticalPairs(vector<int>& nums) {
        unordered_map<int,int>mpp;
        for(int i=0;i<nums.size();i++){
            mpp[nums[i]]++;
        }
        int cnt=0;
        for(auto it:mpp){
            cnt+=(it.second*(it.second-1)/2);
        }
        return cnt;
    }
};