class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        long long total=accumulate(nums.begin(),nums.end(),0LL);
        long long left=0,right=0;
        int ans=0,mini=INT_MAX,idx=0;
        int n=nums.size();

        for(int i=0;i<n;i++){
            left+=nums[i];
            right=total-left;

            if(i==n-1){
                ans=abs(left/(i+1));
            }
            else{
                ans=abs((left/(i+1))-(right/(n-i-1)));
            }

            if(ans<mini){
                mini=ans;
                idx=i;
            }
        }
        return idx;
    }
};