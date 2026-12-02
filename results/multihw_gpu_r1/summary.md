# Multi-hardware evaluation

Runs: c6g_r1, c6i_r1, c7a_r1, c7g_r1, c7i_r1, g5_r1, g6_r1, laptopA  
Models: deepseek-r1_1.5b, falcon3_1b, gemma2_2b, granite3.1-moe_1b, qwen_1.8b, tinyllama  
Seeds: [42, 43, 44, 45, 46, 47, 48, 49, 50, 51]  
Chance (models): 0.167

## E1 within run (prompt-grouped 5-fold CV)

```
    run feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
 c6g_r1       all35     0.997   0.001  0.992  1.000    0.997     599       10
 c6g_r1      size21     0.927   0.003  0.907  0.948    0.927     599       10
 c6g_r1    timing14     0.975   0.002  0.962  0.987    0.974     599       10
 c6g_r1       meta3     0.747   0.005  0.718  0.788    0.749     599       10
 c6g_r1  invariant3     0.867   0.003  0.840  0.891    0.867     599       10
 c6i_r1       all35     0.998   0.001  0.988  1.000    0.998     599       10
 c6i_r1      size21     0.921   0.005  0.900  0.943    0.921     599       10
 c6i_r1    timing14     0.963   0.002  0.950  0.978    0.963     599       10
 c6i_r1       meta3     0.895   0.005  0.875  0.925    0.895     599       10
 c6i_r1  invariant3     0.679   0.003  0.641  0.718    0.678     599       10
 c7a_r1       all35     0.998   0.001  0.992  1.000    0.998     599       10
 c7a_r1      size21     0.918   0.004  0.900  0.943    0.918     599       10
 c7a_r1    timing14     0.992   0.001  0.983  0.998    0.992     599       10
 c7a_r1       meta3     0.898   0.003  0.876  0.928    0.899     599       10
 c7a_r1  invariant3     0.862   0.004  0.831  0.887    0.861     599       10
 c7g_r1       all35     0.994   0.001  0.987  1.000    0.994     598       10
 c7g_r1      size21     0.921   0.003  0.900  0.943    0.921     598       10
 c7g_r1    timing14     0.987   0.002  0.973  0.993    0.987     598       10
 c7g_r1       meta3     0.661   0.002  0.619  0.696    0.658     598       10
 c7g_r1  invariant3     0.936   0.002  0.915  0.953    0.936     598       10
 c7i_r1       all35     0.997   0.000  0.992  1.000    0.997     600       10
 c7i_r1      size21     0.911   0.005  0.885  0.930    0.911     600       10
 c7i_r1    timing14     0.979   0.003  0.963  0.987    0.979     600       10
 c7i_r1       meta3     0.884   0.003  0.862  0.913    0.884     600       10
 c7i_r1  invariant3     0.779   0.004  0.745  0.810    0.778     600       10
  g5_r1       all35     0.997   0.001  0.992  1.000    0.997     600       10
  g5_r1      size21     0.917   0.003  0.890  0.935    0.917     600       10
  g5_r1    timing14     0.985   0.001  0.973  0.992    0.985     600       10
  g5_r1       meta3     0.842   0.002  0.815  0.872    0.843     600       10
  g5_r1  invariant3     0.792   0.003  0.760  0.825    0.792     600       10
  g6_r1       all35     1.000   0.000  1.000  1.000    1.000     599       10
  g6_r1      size21     0.936   0.003  0.915  0.953    0.936     599       10
  g6_r1    timing14     0.999   0.001  0.995  1.000    0.999     599       10
  g6_r1       meta3     0.853   0.005  0.816  0.873    0.853     599       10
  g6_r1  invariant3     0.758   0.004  0.725  0.788    0.760     599       10
laptopA       all35     0.990   0.001  0.982  0.997    0.990     600       10
laptopA      size21     0.927   0.004  0.910  0.950    0.927     600       10
laptopA    timing14     0.941   0.002  0.922  0.960    0.941     600       10
laptopA       meta3     0.875   0.004  0.850  0.902    0.875     600       10
laptopA  invariant3     0.725   0.004  0.687  0.762    0.725     600       10
```

## E3 pairwise hardware transfer

```
train_hw test_hw  prompts feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     c6g     c6i disjoint       all35     0.192   0.009  0.157  0.222    0.109     599       10
     c6g     c6i disjoint      size21     0.911   0.002  0.886  0.933    0.911     599       10
     c6g     c6i disjoint    timing14     0.188   0.001  0.155  0.220    0.104     599       10
     c6g     c6i disjoint       meta3     0.304   0.001  0.264  0.342    0.220     599       10
     c6g     c6i disjoint  invariant3     0.307   0.009  0.269  0.342    0.239     599       10
     c6g     c7a disjoint       all35     0.668   0.001  0.629  0.703    0.579     599       10
     c6g     c7a disjoint      size21     0.924   0.002  0.902  0.943    0.924     599       10
     c6g     c7a disjoint    timing14     0.380   0.017  0.347  0.426    0.310     599       10
     c6g     c7a disjoint       meta3     0.565   0.004  0.524  0.601    0.557     599       10
     c6g     c7a disjoint  invariant3     0.389   0.002  0.347  0.424    0.333     599       10
     c6g     c7g disjoint       all35     0.447   0.010  0.410  0.495    0.387     598       10
     c6g     c7g disjoint      size21     0.931   0.003  0.906  0.950    0.931     598       10
     c6g     c7g disjoint    timing14     0.243   0.003  0.211  0.281    0.150     598       10
     c6g     c7g disjoint       meta3     0.530   0.005  0.483  0.565    0.510     598       10
     c6g     c7g disjoint  invariant3     0.317   0.006  0.279  0.349    0.288     598       10
     c6g     c7i disjoint       all35     0.193   0.012  0.158  0.220    0.111     600       10
     c6g     c7i disjoint      size21     0.908   0.004  0.887  0.933    0.908     600       10
     c6g     c7i disjoint    timing14     0.188   0.000  0.158  0.220    0.107     600       10
     c6g     c7i disjoint       meta3     0.324   0.003  0.292  0.367    0.235     600       10
     c6g     c7i disjoint  invariant3     0.357   0.008  0.320  0.393    0.299     600       10
     c6g      g5 disjoint       all35     0.210   0.003  0.173  0.238    0.126     600       10
     c6g      g5 disjoint      size21     0.922   0.002  0.897  0.942    0.922     600       10
     c6g      g5 disjoint    timing14     0.192   0.002  0.160  0.225    0.088     600       10
     c6g      g5 disjoint       meta3     0.216   0.003  0.180  0.245    0.135     600       10
     c6g      g5 disjoint  invariant3     0.260   0.002  0.223  0.292    0.198     600       10
     c6g      g6 disjoint       all35     0.212   0.003  0.179  0.242    0.128     599       10
     c6g      g6 disjoint      size21     0.940   0.003  0.918  0.957    0.940     599       10
     c6g      g6 disjoint    timing14     0.198   0.002  0.167  0.230    0.099     599       10
     c6g      g6 disjoint       meta3     0.227   0.003  0.195  0.260    0.147     599       10
     c6g      g6 disjoint  invariant3     0.298   0.003  0.259  0.337    0.200     599       10
     c6g laptopA disjoint       all35     0.190   0.011  0.157  0.218    0.103     600       10
     c6g laptopA disjoint      size21     0.927   0.003  0.905  0.947    0.927     600       10
     c6g laptopA disjoint    timing14     0.184   0.001  0.155  0.215    0.096     600       10
     c6g laptopA disjoint       meta3     0.311   0.002  0.273  0.348    0.221     600       10
     c6g laptopA disjoint  invariant3     0.323   0.005  0.292  0.367    0.267     600       10
     c6i     c6g disjoint       all35     0.189   0.001  0.159  0.219    0.097     599       10
     c6i     c6g disjoint      size21     0.919   0.003  0.891  0.935    0.919     599       10
     c6i     c6g disjoint    timing14     0.187   0.000  0.157  0.215    0.094     599       10
     c6i     c6g disjoint       meta3     0.250   0.006  0.210  0.280    0.182     599       10
     c6i     c6g disjoint  invariant3     0.378   0.012  0.359  0.436    0.361     599       10
     c6i     c7a disjoint       all35     0.196   0.002  0.165  0.229    0.151     599       10
     c6i     c7a disjoint      size21     0.930   0.003  0.915  0.955    0.930     599       10
     c6i     c7a disjoint    timing14     0.192   0.002  0.164  0.224    0.143     599       10
     c6i     c7a disjoint       meta3     0.340   0.004  0.304  0.374    0.289     599       10
     c6i     c7a disjoint  invariant3     0.207   0.003  0.172  0.239    0.123     599       10
     c6i     c7g disjoint       all35     0.197   0.001  0.167  0.229    0.112     598       10
     c6i     c7g disjoint      size21     0.921   0.005  0.903  0.945    0.921     598       10
     c6i     c7g disjoint    timing14     0.194   0.000  0.162  0.226    0.106     598       10
     c6i     c7g disjoint       meta3     0.256   0.004  0.217  0.284    0.193     598       10
     c6i     c7g disjoint  invariant3     0.366   0.008  0.333  0.411    0.337     598       10
     c6i     c7i disjoint       all35     0.988   0.002  0.977  0.995    0.988     600       10
     c6i     c7i disjoint      size21     0.908   0.004  0.883  0.930    0.908     600       10
     c6i     c7i disjoint    timing14     0.811   0.002  0.783  0.845    0.789     600       10
     c6i     c7i disjoint       meta3     0.848   0.004  0.822  0.877    0.849     600       10
     c6i     c7i disjoint  invariant3     0.316   0.006  0.282  0.357    0.296     600       10
     c6i      g5 disjoint       all35     0.186   0.001  0.153  0.217    0.083     600       10
     c6i      g5 disjoint      size21     0.927   0.002  0.903  0.947    0.926     600       10
     c6i      g5 disjoint    timing14     0.185   0.000  0.153  0.217    0.082     600       10
     c6i      g5 disjoint       meta3     0.208   0.005  0.172  0.235    0.123     600       10
     c6i      g5 disjoint  invariant3     0.226   0.003  0.195  0.262    0.152     600       10
     c6i      g6 disjoint       all35     0.188   0.001  0.157  0.217    0.086     599       10
     c6i      g6 disjoint      size21     0.934   0.004  0.918  0.955    0.934     599       10
     c6i      g6 disjoint    timing14     0.187   0.000  0.157  0.217    0.085     599       10
     c6i      g6 disjoint       meta3     0.206   0.006  0.177  0.239    0.117     599       10
     c6i      g6 disjoint  invariant3     0.175   0.001  0.144  0.205    0.071     599       10
     c6i laptopA disjoint       all35     0.946   0.007  0.920  0.957    0.946     600       10
     c6i laptopA disjoint      size21     0.923   0.003  0.902  0.945    0.922     600       10
     c6i laptopA disjoint    timing14     0.833   0.005  0.798  0.858    0.830     600       10
     c6i laptopA disjoint       meta3     0.870   0.003  0.843  0.895    0.869     600       10
     c6i laptopA disjoint  invariant3     0.495   0.007  0.458  0.538    0.487     600       10
     c7a     c6g disjoint       all35     0.363   0.009  0.319  0.396    0.296     599       10
     c7a     c6g disjoint      size21     0.933   0.002  0.916  0.955    0.933     599       10
     c7a     c6g disjoint    timing14     0.322   0.006  0.287  0.362    0.251     599       10
     c7a     c6g disjoint       meta3     0.454   0.002  0.416  0.496    0.375     599       10
     c7a     c6g disjoint  invariant3     0.555   0.004  0.516  0.593    0.529     599       10
     c7a     c6i disjoint       all35     0.217   0.025  0.169  0.235    0.148     599       10
     c7a     c6i disjoint      size21     0.919   0.003  0.896  0.938    0.919     599       10
     c7a     c6i disjoint    timing14     0.190   0.001  0.159  0.225    0.108     599       10
     c7a     c6i disjoint       meta3     0.358   0.003  0.321  0.397    0.293     599       10
     c7a     c6i disjoint  invariant3     0.282   0.002  0.247  0.322    0.215     599       10
     c7a     c7g disjoint       all35     0.387   0.002  0.348  0.421    0.321     598       10
     c7a     c7g disjoint      size21     0.929   0.003  0.906  0.950    0.929     598       10
     c7a     c7g disjoint    timing14     0.276   0.006  0.234  0.303    0.229     598       10
     c7a     c7g disjoint       meta3     0.393   0.004  0.355  0.436    0.339     598       10
     c7a     c7g disjoint  invariant3     0.170   0.004  0.142  0.204    0.121     598       10
     c7a     c7i disjoint       all35     0.189   0.001  0.158  0.222    0.105     600       10
     c7a     c7i disjoint      size21     0.912   0.003  0.887  0.933    0.912     600       10
     c7a     c7i disjoint    timing14     0.192   0.001  0.162  0.225    0.107     600       10
     c7a     c7i disjoint       meta3     0.383   0.004  0.350  0.428    0.315     600       10
     c7a     c7i disjoint  invariant3     0.310   0.003  0.272  0.345    0.245     600       10
     c7a      g5 disjoint       all35     0.195   0.001  0.163  0.225    0.100     600       10
     c7a      g5 disjoint      size21     0.921   0.003  0.897  0.940    0.921     600       10
     c7a      g5 disjoint    timing14     0.193   0.001  0.160  0.222    0.097     600       10
     c7a      g5 disjoint       meta3     0.206   0.003  0.172  0.235    0.123     600       10
     c7a      g5 disjoint  invariant3     0.290   0.003  0.252  0.327    0.267     600       10
     c7a      g6 disjoint       all35     0.192   0.000  0.162  0.222    0.095     599       10
     c7a      g6 disjoint      size21     0.942   0.003  0.923  0.962    0.943     599       10
     c7a      g6 disjoint    timing14     0.192   0.000  0.162  0.222    0.095     599       10
     c7a      g6 disjoint       meta3     0.217   0.002  0.184  0.249    0.140     599       10
     c7a      g6 disjoint  invariant3     0.204   0.004  0.182  0.247    0.115     599       10
     c7a laptopA disjoint       all35     0.195   0.008  0.160  0.223    0.110     600       10
     c7a laptopA disjoint      size21     0.918   0.003  0.893  0.940    0.917     600       10
     c7a laptopA disjoint    timing14     0.185   0.000  0.157  0.218    0.099     600       10
     c7a laptopA disjoint       meta3     0.359   0.003  0.322  0.403    0.269     600       10
     c7a laptopA disjoint  invariant3     0.295   0.008  0.250  0.323    0.240     600       10
     c7g     c6g disjoint       all35     0.887   0.025  0.828  0.885    0.885     599       10
     c7g     c6g disjoint      size21     0.925   0.003  0.908  0.950    0.925     599       10
     c7g     c6g disjoint    timing14     0.326   0.007  0.289  0.364    0.207     599       10
     c7g     c6g disjoint       meta3     0.663   0.003  0.624  0.703    0.653     599       10
     c7g     c6g disjoint  invariant3     0.404   0.012  0.379  0.459    0.348     599       10
     c7g     c6i disjoint       all35     0.378   0.012  0.326  0.406    0.275     599       10
     c7g     c6i disjoint      size21     0.915   0.003  0.893  0.938    0.914     599       10
     c7g     c6i disjoint    timing14     0.189   0.002  0.155  0.222    0.097     599       10
     c7g     c6i disjoint       meta3     0.328   0.003  0.292  0.369    0.247     599       10
     c7g     c6i disjoint  invariant3     0.330   0.006  0.285  0.362    0.280     599       10
     c7g     c7a disjoint       all35     0.263   0.015  0.227  0.299    0.196     599       10
     c7g     c7a disjoint      size21     0.927   0.002  0.905  0.945    0.927     599       10
     c7g     c7a disjoint    timing14     0.024   0.003  0.012  0.035    0.031     599       10
     c7g     c7a disjoint       meta3     0.562   0.005  0.524  0.599    0.553     599       10
     c7g     c7a disjoint  invariant3     0.287   0.003  0.250  0.326    0.178     599       10
     c7g     c7i disjoint       all35     0.374   0.013  0.328  0.405    0.269     600       10
     c7g     c7i disjoint      size21     0.906   0.003  0.880  0.928    0.906     600       10
     c7g     c7i disjoint    timing14     0.189   0.001  0.157  0.222    0.096     600       10
     c7g     c7i disjoint       meta3     0.356   0.003  0.325  0.405    0.280     600       10
     c7g     c7i disjoint  invariant3     0.441   0.006  0.407  0.487    0.336     600       10
     c7g      g5 disjoint       all35     0.370   0.016  0.317  0.393    0.241     600       10
     c7g      g5 disjoint      size21     0.925   0.003  0.903  0.947    0.924     600       10
     c7g      g5 disjoint    timing14     0.185   0.001  0.155  0.218    0.089     600       10
     c7g      g5 disjoint       meta3     0.358   0.011  0.322  0.397    0.305     600       10
     c7g      g5 disjoint  invariant3     0.265   0.003  0.230  0.300    0.186     600       10
     c7g      g6 disjoint       all35     0.370   0.012  0.319  0.396    0.243     599       10
     c7g      g6 disjoint      size21     0.923   0.005  0.900  0.943    0.923     599       10
     c7g      g6 disjoint    timing14     0.187   0.001  0.157  0.217    0.091     599       10
     c7g      g6 disjoint       meta3     0.372   0.013  0.317  0.391    0.314     599       10
     c7g      g6 disjoint  invariant3     0.292   0.004  0.247  0.322    0.206     599       10
     c7g laptopA disjoint       all35     0.340   0.007  0.293  0.372    0.233     600       10
     c7g laptopA disjoint      size21     0.922   0.003  0.903  0.945    0.922     600       10
     c7g laptopA disjoint    timing14     0.186   0.004  0.153  0.220    0.096     600       10
     c7g laptopA disjoint       meta3     0.345   0.003  0.310  0.387    0.266     600       10
     c7g laptopA disjoint  invariant3     0.311   0.004  0.275  0.350    0.243     600       10
     c7i     c6g disjoint       all35     0.190   0.000  0.160  0.220    0.101     599       10
     c7i     c6g disjoint      size21     0.933   0.003  0.913  0.955    0.932     599       10
     c7i     c6g disjoint    timing14     0.184   0.001  0.152  0.214    0.088     599       10
     c7i     c6g disjoint       meta3     0.235   0.004  0.205  0.270    0.173     599       10
     c7i     c6g disjoint  invariant3     0.387   0.013  0.324  0.401    0.339     599       10
     c7i     c6i disjoint       all35     0.928   0.022  0.890  0.935    0.925     599       10
     c7i     c6i disjoint      size21     0.905   0.004  0.881  0.928    0.904     599       10
     c7i     c6i disjoint    timing14     0.758   0.006  0.713  0.786    0.736     599       10
     c7i     c6i disjoint       meta3     0.876   0.004  0.851  0.902    0.876     599       10
     c7i     c6i disjoint  invariant3     0.287   0.004  0.252  0.322    0.241     599       10
     c7i     c7a disjoint       all35     0.196   0.001  0.164  0.225    0.138     599       10
     c7i     c7a disjoint      size21     0.921   0.004  0.901  0.943    0.921     599       10
     c7i     c7a disjoint    timing14     0.192   0.001  0.162  0.222    0.149     599       10
     c7i     c7a disjoint       meta3     0.353   0.005  0.309  0.382    0.315     599       10
     c7i     c7a disjoint  invariant3     0.368   0.017  0.352  0.431    0.309     599       10
     c7i     c7g disjoint       all35     0.193   0.001  0.161  0.224    0.106     598       10
     c7i     c7g disjoint      size21     0.923   0.003  0.906  0.948    0.923     598       10
     c7i     c7g disjoint    timing14     0.189   0.000  0.159  0.219    0.097     598       10
     c7i     c7g disjoint       meta3     0.253   0.002  0.222  0.291    0.198     598       10
     c7i     c7g disjoint  invariant3     0.449   0.008  0.410  0.488    0.395     598       10
     c7i      g5 disjoint       all35     0.186   0.001  0.155  0.217    0.083     600       10
     c7i      g5 disjoint      size21     0.924   0.004  0.893  0.938    0.924     600       10
     c7i      g5 disjoint    timing14     0.185   0.000  0.153  0.217    0.082     600       10
     c7i      g5 disjoint       meta3     0.204   0.004  0.168  0.233    0.118     600       10
     c7i      g5 disjoint  invariant3     0.272   0.004  0.233  0.303    0.189     600       10
     c7i      g6 disjoint       all35     0.188   0.001  0.157  0.219    0.086     599       10
     c7i      g6 disjoint      size21     0.936   0.002  0.917  0.955    0.935     599       10
     c7i      g6 disjoint    timing14     0.185   0.000  0.154  0.215    0.081     599       10
     c7i      g6 disjoint       meta3     0.207   0.003  0.170  0.235    0.126     599       10
     c7i      g6 disjoint  invariant3     0.281   0.007  0.254  0.327    0.182     599       10
     c7i laptopA disjoint       all35     0.854   0.018  0.812  0.868    0.852     600       10
     c7i laptopA disjoint      size21     0.929   0.002  0.910  0.950    0.929     600       10
     c7i laptopA disjoint    timing14     0.661   0.005  0.617  0.692    0.607     600       10
     c7i laptopA disjoint       meta3     0.803   0.006  0.775  0.840    0.800     600       10
     c7i laptopA disjoint  invariant3     0.405   0.005  0.368  0.448    0.393     600       10
      g5     c6g disjoint       all35     0.216   0.032  0.180  0.247    0.126     599       10
      g5     c6g disjoint      size21     0.918   0.002  0.895  0.938    0.918     599       10
      g5     c6g disjoint    timing14     0.182   0.000  0.150  0.214    0.076     599       10
      g5     c6g disjoint       meta3     0.301   0.003  0.264  0.336    0.214     599       10
      g5     c6g disjoint  invariant3     0.257   0.022  0.230  0.301    0.239     599       10
      g5     c6i disjoint       all35     0.228   0.037  0.207  0.275    0.144     599       10
      g5     c6i disjoint      size21     0.908   0.004  0.888  0.935    0.908     599       10
      g5     c6i disjoint    timing14     0.187   0.000  0.155  0.220    0.085     599       10
      g5     c6i disjoint       meta3     0.299   0.002  0.262  0.339    0.219     599       10
      g5     c6i disjoint  invariant3     0.269   0.019  0.247  0.321    0.236     599       10
      g5     c7a disjoint       all35     0.222   0.037  0.199  0.269    0.133     599       10
      g5     c7a disjoint      size21     0.924   0.003  0.898  0.940    0.924     599       10
      g5     c7a disjoint    timing14     0.181   0.001  0.152  0.215    0.074     599       10
      g5     c7a disjoint       meta3     0.294   0.002  0.257  0.334    0.214     599       10
      g5     c7a disjoint  invariant3     0.402   0.005  0.369  0.451    0.395     599       10
      g5     c7g disjoint       all35     0.219   0.033  0.189  0.259    0.122     598       10
      g5     c7g disjoint      size21     0.930   0.005  0.908  0.950    0.931     598       10
      g5     c7g disjoint    timing14     0.186   0.000  0.154  0.217    0.081     598       10
      g5     c7g disjoint       meta3     0.298   0.003  0.259  0.334    0.219     598       10
      g5     c7g disjoint  invariant3     0.239   0.024  0.202  0.274    0.200     598       10
      g5     c7i disjoint       all35     0.234   0.040  0.222  0.292    0.151     600       10
      g5     c7i disjoint      size21     0.904   0.004  0.870  0.918    0.905     600       10
      g5     c7i disjoint    timing14     0.188   0.000  0.158  0.220    0.087     600       10
      g5     c7i disjoint       meta3     0.309   0.002  0.270  0.347    0.227     600       10
      g5     c7i disjoint  invariant3     0.168   0.015  0.140  0.200    0.187     600       10
      g5      g6 disjoint       all35     0.686   0.000  0.648  0.721    0.633     599       10
      g5      g6 disjoint      size21     0.930   0.004  0.910  0.950    0.931     599       10
      g5      g6 disjoint    timing14     0.355   0.003  0.314  0.391    0.244     599       10
      g5      g6 disjoint       meta3     0.658   0.005  0.623  0.698    0.629     599       10
      g5      g6 disjoint  invariant3     0.368   0.008  0.329  0.404    0.326     599       10
      g5 laptopA disjoint       all35     0.224   0.037  0.208  0.273    0.137     600       10
      g5 laptopA disjoint      size21     0.913   0.005  0.882  0.930    0.912     600       10
      g5 laptopA disjoint    timing14     0.183   0.000  0.155  0.215    0.079     600       10
      g5 laptopA disjoint       meta3     0.302   0.002  0.267  0.342    0.219     600       10
      g5 laptopA disjoint  invariant3     0.202   0.018  0.178  0.242    0.189     600       10
      g6     c6g disjoint       all35     0.183   0.001  0.152  0.215    0.079     599       10
      g6     c6g disjoint      size21     0.938   0.003  0.917  0.955    0.938     599       10
      g6     c6g disjoint    timing14     0.182   0.000  0.150  0.214    0.075     599       10
      g6     c6g disjoint       meta3     0.323   0.004  0.285  0.359    0.243     599       10
      g6     c6g disjoint  invariant3     0.286   0.008  0.254  0.327    0.260     599       10
      g6     c6i disjoint       all35     0.188   0.001  0.157  0.222    0.087     599       10
      g6     c6i disjoint      size21     0.919   0.005  0.898  0.940    0.919     599       10
      g6     c6i disjoint    timing14     0.187   0.000  0.155  0.220    0.085     599       10
      g6     c6i disjoint       meta3     0.294   0.001  0.259  0.331    0.215     599       10
      g6     c6i disjoint  invariant3     0.185   0.005  0.154  0.217    0.121     599       10
      g6     c7a disjoint       all35     0.181   0.001  0.150  0.215    0.075     599       10
      g6     c7a disjoint      size21     0.926   0.003  0.903  0.945    0.926     599       10
      g6     c7a disjoint    timing14     0.179   0.000  0.149  0.210    0.070     599       10
      g6     c7a disjoint       meta3     0.297   0.002  0.264  0.341    0.221     599       10
      g6     c7a disjoint  invariant3     0.416   0.019  0.402  0.481    0.386     599       10
      g6     c7g disjoint       all35     0.186   0.000  0.154  0.217    0.090     598       10
      g6     c7g disjoint      size21     0.928   0.002  0.905  0.947    0.928     598       10
      g6     c7g disjoint    timing14     0.186   0.000  0.154  0.217    0.075     598       10
      g6     c7g disjoint       meta3     0.316   0.003  0.283  0.358    0.249     598       10
      g6     c7g disjoint  invariant3     0.200   0.005  0.172  0.236    0.146     598       10
      g6     c7i disjoint       all35     0.188   0.000  0.158  0.220    0.087     600       10
      g6     c7i disjoint      size21     0.921   0.003  0.905  0.947    0.921     600       10
      g6     c7i disjoint    timing14     0.188   0.000  0.158  0.220    0.087     600       10
      g6     c7i disjoint       meta3     0.309   0.002  0.275  0.350    0.227     600       10
      g6     c7i disjoint  invariant3     0.238   0.012  0.220  0.290    0.160     600       10
      g6      g5 disjoint       all35     0.783   0.001  0.750  0.815    0.763     600       10
      g6      g5 disjoint      size21     0.932   0.003  0.912  0.952    0.931     600       10
      g6      g5 disjoint    timing14     0.448   0.000  0.407  0.487    0.342     600       10
      g6      g5 disjoint       meta3     0.646   0.005  0.610  0.687    0.608     600       10
      g6      g5 disjoint  invariant3     0.355   0.005  0.315  0.388    0.322     600       10
      g6 laptopA disjoint       all35     0.185   0.001  0.157  0.218    0.081     600       10
      g6 laptopA disjoint      size21     0.916   0.004  0.890  0.937    0.916     600       10
      g6 laptopA disjoint    timing14     0.183   0.000  0.155  0.215    0.079     600       10
      g6 laptopA disjoint       meta3     0.301   0.002  0.267  0.338    0.218     600       10
      g6 laptopA disjoint  invariant3     0.191   0.008  0.157  0.222    0.127     600       10
 laptopA     c6g disjoint       all35     0.286   0.042  0.174  0.237    0.170     599       10
 laptopA     c6g disjoint      size21     0.939   0.002  0.920  0.957    0.939     599       10
 laptopA     c6g disjoint    timing14     0.184   0.000  0.152  0.214    0.087     599       10
 laptopA     c6g disjoint       meta3     0.256   0.006  0.214  0.280    0.186     599       10
 laptopA     c6g disjoint  invariant3     0.358   0.007  0.317  0.396    0.324     599       10
 laptopA     c6i disjoint       all35     0.873   0.006  0.843  0.896    0.861     599       10
 laptopA     c6i disjoint      size21     0.921   0.003  0.896  0.940    0.920     599       10
 laptopA     c6i disjoint    timing14     0.698   0.005  0.661  0.736    0.637     599       10
 laptopA     c6i disjoint       meta3     0.855   0.003  0.821  0.880    0.856     599       10
 laptopA     c6i disjoint  invariant3     0.496   0.005  0.459  0.538    0.479     599       10
 laptopA     c7a disjoint       all35     0.287   0.043  0.167  0.232    0.213     599       10
 laptopA     c7a disjoint      size21     0.933   0.002  0.912  0.952    0.933     599       10
 laptopA     c7a disjoint    timing14     0.184   0.000  0.154  0.214    0.140     599       10
 laptopA     c7a disjoint       meta3     0.312   0.005  0.285  0.356    0.262     599       10
 laptopA     c7a disjoint  invariant3     0.231   0.006  0.192  0.259    0.150     599       10
 laptopA     c7g disjoint       all35     0.295   0.040  0.189  0.254    0.182     598       10
 laptopA     c7g disjoint      size21     0.929   0.003  0.911  0.952    0.929     598       10
 laptopA     c7g disjoint    timing14     0.187   0.000  0.157  0.219    0.086     598       10
 laptopA     c7g disjoint       meta3     0.269   0.006  0.227  0.296    0.208     598       10
 laptopA     c7g disjoint  invariant3     0.308   0.006  0.268  0.344    0.289     598       10
 laptopA     c7i disjoint       all35     0.737   0.010  0.680  0.755    0.691     600       10
 laptopA     c7i disjoint      size21     0.934   0.003  0.920  0.958    0.934     600       10
 laptopA     c7i disjoint    timing14     0.439   0.005  0.400  0.477    0.320     600       10
 laptopA     c7i disjoint       meta3     0.780   0.005  0.745  0.810    0.780     600       10
 laptopA     c7i disjoint  invariant3     0.405   0.007  0.360  0.437    0.400     600       10
 laptopA      g5 disjoint       all35     0.286   0.040  0.178  0.245    0.167     600       10
 laptopA      g5 disjoint      size21     0.930   0.003  0.912  0.950    0.930     600       10
 laptopA      g5 disjoint    timing14     0.185   0.000  0.153  0.217    0.081     600       10
 laptopA      g5 disjoint       meta3     0.221   0.003  0.185  0.252    0.145     600       10
 laptopA      g5 disjoint  invariant3     0.252   0.005  0.213  0.283    0.188     600       10
 laptopA      g6 disjoint       all35     0.283   0.041  0.179  0.244    0.168     599       10
 laptopA      g6 disjoint      size21     0.950   0.004  0.940  0.972    0.950     599       10
 laptopA      g6 disjoint    timing14     0.185   0.000  0.154  0.215    0.082     599       10
 laptopA      g6 disjoint       meta3     0.210   0.005  0.180  0.245    0.129     599       10
 laptopA      g6 disjoint  invariant3     0.212   0.011  0.180  0.245    0.131     599       10
     c6g     c6i   shared       all35     0.189   0.002  0.157  0.219    0.107     599       10
     c6g     c6i   shared      size21     0.921   0.002  0.896  0.942    0.920     599       10
     c6g     c6i   shared    timing14     0.189   0.000  0.157  0.219    0.106     599       10
     c6g     c6i   shared       meta3     0.305   0.001  0.267  0.344    0.220     599       10
     c6g     c6i   shared  invariant3     0.312   0.007  0.284  0.359    0.247     599       10
     c6g     c7a   shared       all35     0.668   0.001  0.629  0.710    0.579     599       10
     c6g     c7a   shared      size21     0.933   0.002  0.917  0.957    0.933     599       10
     c6g     c7a   shared    timing14     0.398   0.022  0.357  0.437    0.319     599       10
     c6g     c7a   shared       meta3     0.563   0.005  0.524  0.604    0.553     599       10
     c6g     c7a   shared  invariant3     0.389   0.004  0.344  0.424    0.334     599       10
     c6g     c7g   shared       all35     0.451   0.007  0.423  0.498    0.388     598       10
     c6g     c7g   shared      size21     0.942   0.003  0.925  0.962    0.943     598       10
     c6g     c7g   shared    timing14     0.239   0.007  0.207  0.278    0.149     598       10
     c6g     c7g   shared       meta3     0.538   0.007  0.500  0.582    0.515     598       10
     c6g     c7g   shared  invariant3     0.306   0.014  0.279  0.353    0.275     598       10
     c6g     c7i   shared       all35     0.189   0.001  0.158  0.220    0.107     600       10
     c6g     c7i   shared      size21     0.917   0.004  0.895  0.940    0.918     600       10
     c6g     c7i   shared    timing14     0.188   0.000  0.158  0.220    0.107     600       10
     c6g     c7i   shared       meta3     0.323   0.003  0.288  0.363    0.231     600       10
     c6g     c7i   shared  invariant3     0.346   0.010  0.320  0.402    0.297     600       10
     c6g      g5   shared       all35     0.212   0.003  0.178  0.247    0.128     600       10
     c6g      g5   shared      size21     0.928   0.003  0.910  0.952    0.928     600       10
     c6g      g5   shared    timing14     0.192   0.001  0.162  0.225    0.090     600       10
     c6g      g5   shared       meta3     0.217   0.005  0.180  0.248    0.134     600       10
     c6g      g5   shared  invariant3     0.265   0.004  0.225  0.292    0.202     600       10
     c6g      g6   shared       all35     0.213   0.002  0.179  0.247    0.130     599       10
     c6g      g6   shared      size21     0.953   0.002  0.938  0.972    0.953     599       10
     c6g      g6   shared    timing14     0.200   0.001  0.167  0.234    0.100     599       10
     c6g      g6   shared       meta3     0.227   0.003  0.187  0.259    0.147     599       10
     c6g      g6   shared  invariant3     0.298   0.004  0.260  0.331    0.200     599       10
     c6g laptopA   shared       all35     0.185   0.001  0.155  0.217    0.099     600       10
     c6g laptopA   shared      size21     0.938   0.003  0.918  0.955    0.937     600       10
     c6g laptopA   shared    timing14     0.185   0.000  0.155  0.217    0.098     600       10
     c6g laptopA   shared       meta3     0.311   0.001  0.275  0.347    0.223     600       10
     c6g laptopA   shared  invariant3     0.317   0.004  0.280  0.355    0.262     600       10
     c6i     c6g   shared       all35     0.189   0.000  0.157  0.220    0.097     599       10
     c6i     c6g   shared      size21     0.937   0.003  0.915  0.955    0.937     599       10
     c6i     c6g   shared    timing14     0.187   0.000  0.155  0.217    0.094     599       10
     c6i     c6g   shared       meta3     0.219   0.005  0.195  0.264    0.142     599       10
     c6i     c6g   shared  invariant3     0.367   0.018  0.332  0.409    0.348     599       10
     c6i     c7a   shared       all35     0.198   0.002  0.167  0.229    0.153     599       10
     c6i     c7a   shared      size21     0.937   0.003  0.915  0.955    0.937     599       10
     c6i     c7a   shared    timing14     0.192   0.001  0.159  0.222    0.143     599       10
     c6i     c7a   shared       meta3     0.330   0.012  0.301  0.377    0.279     599       10
     c6i     c7a   shared  invariant3     0.205   0.003  0.175  0.240    0.116     599       10
     c6i     c7g   shared       all35     0.198   0.001  0.167  0.232    0.114     598       10
     c6i     c7g   shared      size21     0.935   0.003  0.918  0.958    0.935     598       10
     c6i     c7g   shared    timing14     0.194   0.000  0.162  0.226    0.106     598       10
     c6i     c7g   shared       meta3     0.229   0.002  0.199  0.264    0.159     598       10
     c6i     c7g   shared  invariant3     0.352   0.014  0.306  0.376    0.319     598       10
     c6i     c7i   shared       all35     0.991   0.001  0.978  0.997    0.991     600       10
     c6i     c7i   shared      size21     0.922   0.003  0.898  0.942    0.922     600       10
     c6i     c7i   shared    timing14     0.815   0.003  0.783  0.843    0.794     600       10
     c6i     c7i   shared       meta3     0.871   0.006  0.848  0.900    0.870     600       10
     c6i     c7i   shared  invariant3     0.302   0.008  0.260  0.330    0.273     600       10
     c6i      g5   shared       all35     0.187   0.000  0.155  0.218    0.085     600       10
     c6i      g5   shared      size21     0.930   0.002  0.908  0.950    0.930     600       10
     c6i      g5   shared    timing14     0.185   0.000  0.153  0.217    0.082     600       10
     c6i      g5   shared       meta3     0.212   0.002  0.182  0.248    0.129     600       10
     c6i      g5   shared  invariant3     0.217   0.003  0.187  0.255    0.138     600       10
     c6i      g6   shared       all35     0.189   0.000  0.157  0.220    0.088     599       10
     c6i      g6   shared      size21     0.951   0.005  0.932  0.967    0.951     599       10
     c6i      g6   shared    timing14     0.187   0.000  0.155  0.219    0.085     599       10
     c6i      g6   shared       meta3     0.204   0.001  0.170  0.237    0.113     599       10
     c6i      g6   shared  invariant3     0.175   0.000  0.145  0.207    0.066     599       10
     c6i laptopA   shared       all35     0.952   0.006  0.917  0.955    0.952     600       10
     c6i laptopA   shared      size21     0.935   0.003  0.912  0.952    0.935     600       10
     c6i laptopA   shared    timing14     0.848   0.004  0.820  0.878    0.846     600       10
     c6i laptopA   shared       meta3     0.887   0.004  0.865  0.917    0.886     600       10
     c6i laptopA   shared  invariant3     0.492   0.006  0.445  0.525    0.483     600       10
     c7a     c6g   shared       all35     0.362   0.006  0.321  0.399    0.294     599       10
     c7a     c6g   shared      size21     0.939   0.004  0.925  0.962    0.939     599       10
     c7a     c6g   shared    timing14     0.318   0.007  0.277  0.351    0.249     599       10
     c7a     c6g   shared       meta3     0.447   0.004  0.402  0.484    0.368     599       10
     c7a     c6g   shared  invariant3     0.557   0.003  0.514  0.591    0.530     599       10
     c7a     c6i   shared       all35     0.210   0.012  0.170  0.235    0.142     599       10
     c7a     c6i   shared      size21     0.923   0.002  0.903  0.947    0.923     599       10
     c7a     c6i   shared    timing14     0.190   0.001  0.159  0.222    0.107     599       10
     c7a     c6i   shared       meta3     0.346   0.004  0.304  0.381    0.282     599       10
     c7a     c6i   shared  invariant3     0.282   0.004  0.244  0.321    0.212     599       10
     c7a     c7g   shared       all35     0.386   0.002  0.346  0.426    0.321     598       10
     c7a     c7g   shared      size21     0.935   0.002  0.910  0.952    0.935     598       10
     c7a     c7g   shared    timing14     0.277   0.007  0.242  0.318    0.232     598       10
     c7a     c7g   shared       meta3     0.401   0.006  0.365  0.446    0.350     598       10
     c7a     c7g   shared  invariant3     0.165   0.013  0.125  0.181    0.121     598       10
     c7a     c7i   shared       all35     0.190   0.002  0.163  0.225    0.106     600       10
     c7a     c7i   shared      size21     0.914   0.003  0.892  0.937    0.914     600       10
     c7a     c7i   shared    timing14     0.191   0.002  0.163  0.225    0.106     600       10
     c7a     c7i   shared       meta3     0.369   0.007  0.327  0.405    0.298     600       10
     c7a     c7i   shared  invariant3     0.312   0.003  0.277  0.355    0.247     600       10
     c7a      g5   shared       all35     0.197   0.000  0.163  0.228    0.104     600       10
     c7a      g5   shared      size21     0.926   0.002  0.908  0.948    0.926     600       10
     c7a      g5   shared    timing14     0.193   0.000  0.160  0.225    0.098     600       10
     c7a      g5   shared       meta3     0.208   0.002  0.170  0.238    0.126     600       10
     c7a      g5   shared  invariant3     0.290   0.004  0.247  0.320    0.264     600       10
     c7a      g6   shared       all35     0.195   0.000  0.164  0.227    0.101     599       10
     c7a      g6   shared      size21     0.948   0.003  0.930  0.965    0.948     599       10
     c7a      g6   shared    timing14     0.192   0.001  0.160  0.224    0.094     599       10
     c7a      g6   shared       meta3     0.215   0.002  0.184  0.250    0.137     599       10
     c7a      g6   shared  invariant3     0.202   0.002  0.174  0.239    0.111     599       10
     c7a laptopA   shared       all35     0.197   0.005  0.168  0.228    0.112     600       10
     c7a laptopA   shared      size21     0.934   0.003  0.922  0.958    0.933     600       10
     c7a laptopA   shared    timing14     0.185   0.000  0.155  0.217    0.099     600       10
     c7a laptopA   shared       meta3     0.353   0.003  0.313  0.388    0.260     600       10
     c7a laptopA   shared  invariant3     0.287   0.011  0.232  0.308    0.233     600       10
     c7g     c6g   shared       all35     0.901   0.051  0.933  0.968    0.895     599       10
     c7g     c6g   shared      size21     0.935   0.005  0.923  0.962    0.935     599       10
     c7g     c6g   shared    timing14     0.333   0.005  0.304  0.377    0.205     599       10
     c7g     c6g   shared       meta3     0.671   0.004  0.638  0.715    0.655     599       10
     c7g     c6g   shared  invariant3     0.403   0.018  0.374  0.459    0.348     599       10
     c7g     c6i   shared       all35     0.390   0.039  0.412  0.501    0.271     599       10
     c7g     c6i   shared      size21     0.927   0.005  0.910  0.952    0.927     599       10
     c7g     c6i   shared    timing14     0.188   0.001  0.157  0.219    0.095     599       10
     c7g     c6i   shared       meta3     0.343   0.005  0.311  0.387    0.270     599       10
     c7g     c6i   shared  invariant3     0.324   0.011  0.295  0.374    0.267     599       10
     c7g     c7a   shared       all35     0.261   0.048  0.272  0.347    0.191     599       10
     c7g     c7a   shared      size21     0.934   0.003  0.920  0.957    0.934     599       10
     c7g     c7a   shared    timing14     0.023   0.004  0.013  0.035    0.029     599       10
     c7g     c7a   shared       meta3     0.565   0.011  0.519  0.604    0.560     599       10
     c7g     c7a   shared  invariant3     0.290   0.001  0.255  0.329    0.178     599       10
     c7g     c7i   shared       all35     0.384   0.029  0.385  0.470    0.265     600       10
     c7g     c7i   shared      size21     0.915   0.003  0.893  0.938    0.916     600       10
     c7g     c7i   shared    timing14     0.188   0.000  0.158  0.220    0.095     600       10
     c7g     c7i   shared       meta3     0.375   0.004  0.337  0.413    0.309     600       10
     c7g     c7i   shared  invariant3     0.444   0.009  0.417  0.500    0.333     600       10
     c7g      g5   shared       all35     0.356   0.004  0.320  0.400    0.219     600       10
     c7g      g5   shared      size21     0.929   0.002  0.913  0.953    0.929     600       10
     c7g      g5   shared    timing14     0.185   0.000  0.153  0.217    0.088     600       10
     c7g      g5   shared       meta3     0.343   0.029  0.327  0.407    0.283     600       10
     c7g      g5   shared  invariant3     0.264   0.002  0.227  0.302    0.185     600       10
     c7g      g6   shared       all35     0.360   0.006  0.324  0.402    0.225     599       10
     c7g      g6   shared      size21     0.936   0.002  0.922  0.962    0.936     599       10
     c7g      g6   shared    timing14     0.188   0.002  0.159  0.224    0.093     599       10
     c7g      g6   shared       meta3     0.357   0.033  0.349  0.429    0.292     599       10
     c7g      g6   shared  invariant3     0.298   0.007  0.264  0.337    0.209     599       10
     c7g laptopA   shared       all35     0.359   0.006  0.325  0.407    0.236     600       10
     c7g laptopA   shared      size21     0.925   0.003  0.900  0.943    0.925     600       10
     c7g laptopA   shared    timing14     0.184   0.001  0.153  0.213    0.093     600       10
     c7g laptopA   shared       meta3     0.364   0.005  0.332  0.415    0.293     600       10
     c7g laptopA   shared  invariant3     0.307   0.006  0.257  0.335    0.236     600       10
     c7i     c6g   shared       all35     0.191   0.001  0.159  0.222    0.101     599       10
     c7i     c6g   shared      size21     0.933   0.004  0.915  0.955    0.933     599       10
     c7i     c6g   shared    timing14     0.184   0.001  0.152  0.215    0.088     599       10
     c7i     c6g   shared       meta3     0.228   0.005  0.199  0.269    0.158     599       10
     c7i     c6g   shared  invariant3     0.393   0.013  0.357  0.434    0.345     599       10
     c7i     c6i   shared       all35     0.930   0.022  0.896  0.938    0.927     599       10
     c7i     c6i   shared      size21     0.916   0.003  0.893  0.938    0.915     599       10
     c7i     c6i   shared    timing14     0.761   0.006  0.735  0.800    0.739     599       10
     c7i     c6i   shared       meta3     0.892   0.003  0.871  0.922    0.893     599       10
     c7i     c6i   shared  invariant3     0.295   0.005  0.257  0.324    0.252     599       10
     c7i     c7a   shared       all35     0.197   0.003  0.165  0.227    0.139     599       10
     c7i     c7a   shared      size21     0.932   0.003  0.912  0.952    0.932     599       10
     c7i     c7a   shared    timing14     0.195   0.001  0.164  0.225    0.152     599       10
     c7i     c7a   shared       meta3     0.345   0.004  0.311  0.389    0.303     599       10
     c7i     c7a   shared  invariant3     0.372   0.030  0.282  0.356    0.304     599       10
     c7i     c7g   shared       all35     0.193   0.002  0.161  0.224    0.106     598       10
     c7i     c7g   shared      size21     0.930   0.001  0.908  0.950    0.930     598       10
     c7i     c7g   shared    timing14     0.188   0.001  0.156  0.219    0.095     598       10
     c7i     c7g   shared       meta3     0.247   0.002  0.214  0.283    0.188     598       10
     c7i     c7g   shared  invariant3     0.445   0.010  0.401  0.478    0.385     598       10
     c7i      g5   shared       all35     0.187   0.000  0.155  0.218    0.085     600       10
     c7i      g5   shared      size21     0.930   0.003  0.912  0.952    0.930     600       10
     c7i      g5   shared    timing14     0.185   0.000  0.153  0.217    0.082     600       10
     c7i      g5   shared       meta3     0.213   0.003  0.172  0.237    0.133     600       10
     c7i      g5   shared  invariant3     0.265   0.005  0.233  0.303    0.185     600       10
     c7i      g6   shared       all35     0.189   0.000  0.157  0.220    0.088     599       10
     c7i      g6   shared      size21     0.949   0.004  0.927  0.963    0.949     599       10
     c7i      g6   shared    timing14     0.185   0.000  0.154  0.217    0.081     599       10
     c7i      g6   shared       meta3     0.213   0.004  0.174  0.240    0.134     599       10
     c7i      g6   shared  invariant3     0.268   0.009  0.240  0.309    0.158     599       10
     c7i laptopA   shared       all35     0.870   0.019  0.840  0.897    0.870     600       10
     c7i laptopA   shared      size21     0.932   0.003  0.913  0.953    0.931     600       10
     c7i laptopA   shared    timing14     0.666   0.006  0.628  0.705    0.614     600       10
     c7i laptopA   shared       meta3     0.816   0.007  0.778  0.842    0.813     600       10
     c7i laptopA   shared  invariant3     0.422   0.003  0.383  0.465    0.411     600       10
      g5     c6g   shared       all35     0.192   0.018  0.154  0.217    0.092     599       10
      g5     c6g   shared      size21     0.929   0.003  0.907  0.950    0.929     599       10
      g5     c6g   shared    timing14     0.184   0.000  0.154  0.217    0.079     599       10
      g5     c6g   shared       meta3     0.306   0.001  0.269  0.344    0.219     599       10
      g5     c6g   shared  invariant3     0.250   0.034  0.239  0.309    0.229     599       10
      g5     c6i   shared       all35     0.208   0.030  0.157  0.219    0.116     599       10
      g5     c6i   shared      size21     0.920   0.004  0.905  0.945    0.920     599       10
      g5     c6i   shared    timing14     0.189   0.000  0.157  0.219    0.087     599       10
      g5     c6i   shared       meta3     0.300   0.002  0.262  0.336    0.220     599       10
      g5     c6i   shared  invariant3     0.268   0.025  0.259  0.329    0.226     599       10
      g5     c7a   shared       all35     0.197   0.025  0.152  0.212    0.100     599       10
      g5     c7a   shared      size21     0.936   0.003  0.912  0.952    0.936     599       10
      g5     c7a   shared    timing14     0.182   0.001  0.152  0.212    0.076     599       10
      g5     c7a   shared       meta3     0.295   0.002  0.259  0.331    0.214     599       10
      g5     c7a   shared  invariant3     0.402   0.007  0.349  0.427    0.392     599       10
      g5     c7g   shared       all35     0.194   0.014  0.156  0.219    0.095     598       10
      g5     c7g   shared      size21     0.939   0.004  0.923  0.960    0.940     598       10
      g5     c7g   shared    timing14     0.186   0.000  0.156  0.219    0.081     598       10
      g5     c7g   shared       meta3     0.302   0.005  0.264  0.341    0.227     598       10
      g5     c7g   shared  invariant3     0.245   0.036  0.216  0.283    0.206     598       10
      g5     c7i   shared       all35     0.211   0.040  0.158  0.220    0.119     600       10
      g5     c7i   shared      size21     0.915   0.006  0.900  0.945    0.916     600       10
      g5     c7i   shared    timing14     0.188   0.000  0.158  0.220    0.087     600       10
      g5     c7i   shared       meta3     0.306   0.002  0.267  0.342    0.223     600       10
      g5     c7i   shared  invariant3     0.164   0.020  0.158  0.225    0.184     600       10
      g5      g6   shared       all35     0.686   0.000  0.648  0.723    0.633     599       10
      g5      g6   shared      size21     0.937   0.003  0.915  0.953    0.938     599       10
      g5      g6   shared    timing14     0.353   0.001  0.316  0.389    0.239     599       10
      g5      g6   shared       meta3     0.656   0.005  0.616  0.693    0.621     599       10
      g5      g6   shared  invariant3     0.374   0.003  0.336  0.412    0.334     599       10
      g5 laptopA   shared       all35     0.200   0.026  0.155  0.217    0.105     600       10
      g5 laptopA   shared      size21     0.927   0.005  0.908  0.948    0.926     600       10
      g5 laptopA   shared    timing14     0.185   0.000  0.155  0.217    0.081     600       10
      g5 laptopA   shared       meta3     0.300   0.002  0.260  0.333    0.215     600       10
      g5 laptopA   shared  invariant3     0.201   0.026  0.190  0.253    0.186     600       10
      g6     c6g   shared       all35     0.183   0.001  0.154  0.217    0.079     599       10
      g6     c6g   shared      size21     0.943   0.003  0.918  0.958    0.943     599       10
      g6     c6g   shared    timing14     0.182   0.000  0.152  0.214    0.075     599       10
      g6     c6g   shared       meta3     0.323   0.002  0.285  0.361    0.242     599       10
      g6     c6g   shared  invariant3     0.285   0.013  0.267  0.344    0.248     599       10
      g6     c6i   shared       all35     0.188   0.001  0.157  0.219    0.087     599       10
      g6     c6i   shared      size21     0.926   0.002  0.903  0.947    0.925     599       10
      g6     c6i   shared    timing14     0.187   0.000  0.155  0.217    0.085     599       10
      g6     c6i   shared       meta3     0.294   0.001  0.260  0.334    0.214     599       10
      g6     c6i   shared  invariant3     0.194   0.007  0.169  0.234    0.117     599       10
      g6     c7a   shared       all35     0.181   0.001  0.152  0.212    0.075     599       10
      g6     c7a   shared      size21     0.933   0.003  0.907  0.948    0.933     599       10
      g6     c7a   shared    timing14     0.179   0.000  0.149  0.209    0.070     599       10
      g6     c7a   shared       meta3     0.296   0.002  0.259  0.334    0.219     599       10
      g6     c7a   shared  invariant3     0.436   0.042  0.449  0.533    0.405     599       10
      g6     c7g   shared       all35     0.186   0.000  0.156  0.219    0.089     598       10
      g6     c7g   shared      size21     0.936   0.003  0.918  0.958    0.936     598       10
      g6     c7g   shared    timing14     0.186   0.000  0.156  0.219    0.075     598       10
      g6     c7g   shared       meta3     0.317   0.003  0.279  0.356    0.253     598       10
      g6     c7g   shared  invariant3     0.201   0.006  0.166  0.231    0.133     598       10
      g6     c7i   shared       all35     0.188   0.000  0.158  0.220    0.087     600       10
      g6     c7i   shared      size21     0.932   0.004  0.918  0.957    0.932     600       10
      g6     c7i   shared    timing14     0.188   0.000  0.158  0.220    0.087     600       10
      g6     c7i   shared       meta3     0.312   0.003  0.273  0.348    0.229     600       10
      g6     c7i   shared  invariant3     0.241   0.022  0.212  0.285    0.155     600       10
      g6      g5   shared       all35     0.786   0.001  0.752  0.818    0.765     600       10
      g6      g5   shared      size21     0.934   0.002  0.913  0.953    0.934     600       10
      g6      g5   shared    timing14     0.452   0.000  0.412  0.492    0.345     600       10
      g6      g5   shared       meta3     0.647   0.009  0.600  0.675    0.605     600       10
      g6      g5   shared  invariant3     0.356   0.011  0.322  0.400    0.319     600       10
      g6 laptopA   shared       all35     0.185   0.001  0.155  0.217    0.081     600       10
      g6 laptopA   shared      size21     0.937   0.003  0.912  0.952    0.937     600       10
      g6 laptopA   shared    timing14     0.183   0.000  0.153  0.215    0.079     600       10
      g6 laptopA   shared       meta3     0.302   0.004  0.262  0.335    0.220     600       10
      g6 laptopA   shared  invariant3     0.197   0.005  0.168  0.233    0.123     600       10
 laptopA     c6g   shared       all35     0.293   0.071  0.157  0.220    0.175     599       10
 laptopA     c6g   shared      size21     0.943   0.002  0.923  0.962    0.943     599       10
 laptopA     c6g   shared    timing14     0.184   0.000  0.152  0.215    0.087     599       10
 laptopA     c6g   shared       meta3     0.248   0.010  0.205  0.272    0.176     599       10
 laptopA     c6g   shared  invariant3     0.353   0.004  0.312  0.389    0.310     599       10
 laptopA     c6i   shared       all35     0.864   0.015  0.860  0.912    0.845     599       10
 laptopA     c6i   shared      size21     0.918   0.003  0.890  0.935    0.917     599       10
 laptopA     c6i   shared    timing14     0.687   0.017  0.638  0.711    0.619     599       10
 laptopA     c6i   shared       meta3     0.872   0.004  0.836  0.892    0.873     599       10
 laptopA     c6i   shared  invariant3     0.499   0.005  0.459  0.541    0.488     599       10
 laptopA     c7a   shared       all35     0.291   0.071  0.157  0.220    0.212     599       10
 laptopA     c7a   shared      size21     0.939   0.003  0.920  0.957    0.939     599       10
 laptopA     c7a   shared    timing14     0.184   0.000  0.152  0.215    0.140     599       10
 laptopA     c7a   shared       meta3     0.298   0.007  0.260  0.334    0.249     599       10
 laptopA     c7a   shared  invariant3     0.232   0.017  0.194  0.260    0.146     599       10
 laptopA     c7g   shared       all35     0.307   0.072  0.162  0.226    0.188     598       10
 laptopA     c7g   shared      size21     0.933   0.003  0.906  0.948    0.933     598       10
 laptopA     c7g   shared    timing14     0.187   0.000  0.156  0.219    0.086     598       10
 laptopA     c7g   shared       meta3     0.253   0.010  0.211  0.278    0.186     598       10
 laptopA     c7g   shared  invariant3     0.283   0.009  0.251  0.319    0.256     598       10
 laptopA     c7i   shared       all35     0.738   0.017  0.660  0.732    0.687     600       10
 laptopA     c7i   shared      size21     0.930   0.003  0.902  0.945    0.930     600       10
 laptopA     c7i   shared    timing14     0.435   0.003  0.397  0.477    0.312     600       10
 laptopA     c7i   shared       meta3     0.786   0.004  0.747  0.815    0.787     600       10
 laptopA     c7i   shared  invariant3     0.404   0.013  0.355  0.430    0.397     600       10
 laptopA      g5   shared       all35     0.291   0.070  0.153  0.217    0.168     600       10
 laptopA      g5   shared      size21     0.938   0.003  0.917  0.957    0.937     600       10
 laptopA      g5   shared    timing14     0.185   0.000  0.153  0.217    0.081     600       10
 laptopA      g5   shared       meta3     0.217   0.006  0.178  0.248    0.139     600       10
 laptopA      g5   shared  invariant3     0.245   0.016  0.205  0.273    0.176     600       10
 laptopA      g6   shared       all35     0.292   0.071  0.155  0.219    0.171     599       10
 laptopA      g6   shared      size21     0.953   0.003  0.937  0.970    0.953     599       10
 laptopA      g6   shared    timing14     0.185   0.000  0.154  0.217    0.082     599       10
 laptopA      g6   shared       meta3     0.208   0.004  0.172  0.235    0.127     599       10
 laptopA      g6   shared  invariant3     0.201   0.034  0.144  0.204    0.100     599       10
```

## E4 leave-one-hardware-out

```
held_out  prompts feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     c6g disjoint       all35     0.913   0.006  0.888  0.933    0.911     599       10
     c6g disjoint      size21     0.956   0.003  0.938  0.972    0.956     599       10
     c6g disjoint    timing14     0.158   0.006  0.120  0.177    0.142     599       10
     c6g disjoint       meta3     0.483   0.008  0.449  0.529    0.448     599       10
     c6g disjoint  invariant3     0.415   0.005  0.381  0.462    0.410     599       10
     c6i disjoint       all35     0.983   0.002  0.973  0.993    0.983     599       10
     c6i disjoint      size21     0.935   0.002  0.918  0.957    0.935     599       10
     c6i disjoint    timing14     0.805   0.004  0.778  0.841    0.801     599       10
     c6i disjoint       meta3     0.748   0.003  0.711  0.780    0.750     599       10
     c6i disjoint  invariant3     0.373   0.005  0.337  0.414    0.348     599       10
     c7a disjoint       all35     0.686   0.008  0.639  0.713    0.667     599       10
     c7a disjoint      size21     0.953   0.003  0.935  0.968    0.953     599       10
     c7a disjoint    timing14     0.023   0.001  0.012  0.035    0.019     599       10
     c7a disjoint       meta3     0.506   0.003  0.471  0.551    0.486     599       10
     c7a disjoint  invariant3     0.389   0.001  0.349  0.427    0.339     599       10
     c7g disjoint       all35     0.923   0.004  0.893  0.938    0.920     598       10
     c7g disjoint      size21     0.951   0.002  0.930  0.967    0.951     598       10
     c7g disjoint    timing14     0.199   0.002  0.172  0.232    0.120     598       10
     c7g disjoint       meta3     0.529   0.003  0.488  0.574    0.483     598       10
     c7g disjoint  invariant3     0.292   0.005  0.249  0.323    0.302     598       10
     c7i disjoint       all35     0.979   0.003  0.968  0.990    0.979     600       10
     c7i disjoint      size21     0.935   0.002  0.917  0.955    0.934     600       10
     c7i disjoint    timing14     0.716   0.007  0.677  0.747    0.688     600       10
     c7i disjoint       meta3     0.742   0.006  0.700  0.773    0.740     600       10
     c7i disjoint  invariant3     0.341   0.006  0.303  0.383    0.338     600       10
      g5 disjoint       all35     0.932   0.008  0.907  0.948    0.932     600       10
      g5 disjoint      size21     0.947   0.002  0.930  0.965    0.946     600       10
      g5 disjoint    timing14     0.370   0.004  0.337  0.413    0.242     600       10
      g5 disjoint       meta3     0.586   0.008  0.558  0.635    0.568     600       10
      g5 disjoint  invariant3     0.361   0.004  0.322  0.397    0.327     600       10
      g6 disjoint       all35     0.965   0.002  0.952  0.980    0.965     599       10
      g6 disjoint      size21     0.967   0.001  0.952  0.980    0.967     599       10
      g6 disjoint    timing14     0.223   0.019  0.197  0.262    0.149     599       10
      g6 disjoint       meta3     0.584   0.009  0.544  0.619    0.561     599       10
      g6 disjoint  invariant3     0.339   0.003  0.295  0.372    0.275     599       10
 laptopA disjoint       all35     0.909   0.003  0.888  0.933    0.909     600       10
 laptopA disjoint      size21     0.955   0.003  0.935  0.970    0.955     600       10
 laptopA disjoint    timing14     0.673   0.004  0.637  0.713    0.653     600       10
 laptopA disjoint       meta3     0.709   0.006  0.677  0.748    0.703     600       10
 laptopA disjoint  invariant3     0.470   0.005  0.440  0.517    0.459     600       10
     c6g   shared       all35     0.923   0.004  0.898  0.943    0.922     599       10
     c6g   shared      size21     0.964   0.002  0.943  0.975    0.963     599       10
     c6g   shared    timing14     0.159   0.004  0.127  0.185    0.145     599       10
     c6g   shared       meta3     0.480   0.009  0.442  0.521    0.448     599       10
     c6g   shared  invariant3     0.424   0.008  0.387  0.469    0.417     599       10
     c6i   shared       all35     0.988   0.001  0.977  0.995    0.988     599       10
     c6i   shared      size21     0.940   0.002  0.921  0.960    0.940     599       10
     c6i   shared    timing14     0.805   0.008  0.773  0.836    0.803     599       10
     c6i   shared       meta3     0.758   0.004  0.730  0.795    0.759     599       10
     c6i   shared  invariant3     0.372   0.007  0.336  0.416    0.348     599       10
     c7a   shared       all35     0.676   0.012  0.631  0.706    0.657     599       10
     c7a   shared      size21     0.960   0.003  0.943  0.975    0.960     599       10
     c7a   shared    timing14     0.025   0.001  0.013  0.037    0.021     599       10
     c7a   shared       meta3     0.513   0.006  0.466  0.549    0.492     599       10
     c7a   shared  invariant3     0.383   0.002  0.339  0.421    0.332     599       10
     c7g   shared       all35     0.922   0.003  0.896  0.941    0.920     598       10
     c7g   shared      size21     0.953   0.003  0.936  0.972    0.952     598       10
     c7g   shared    timing14     0.199   0.001  0.166  0.234    0.120     598       10
     c7g   shared       meta3     0.532   0.003  0.493  0.575    0.486     598       10
     c7g   shared  invariant3     0.285   0.010  0.251  0.324    0.300     598       10
     c7i   shared       all35     0.982   0.003  0.977  0.995    0.982     600       10
     c7i   shared      size21     0.944   0.003  0.923  0.962    0.944     600       10
     c7i   shared    timing14     0.719   0.009  0.690  0.760    0.693     600       10
     c7i   shared       meta3     0.754   0.006  0.708  0.778    0.752     600       10
     c7i   shared  invariant3     0.347   0.013  0.312  0.385    0.346     600       10
      g5   shared       all35     0.931   0.012  0.898  0.943    0.931     600       10
      g5   shared      size21     0.952   0.002  0.932  0.965    0.952     600       10
      g5   shared    timing14     0.367   0.006  0.325  0.403    0.239     600       10
      g5   shared       meta3     0.594   0.016  0.540  0.622    0.569     600       10
      g5   shared  invariant3     0.366   0.005  0.325  0.402    0.337     600       10
      g6   shared       all35     0.971   0.003  0.955  0.983    0.971     599       10
      g6   shared      size21     0.974   0.001  0.962  0.987    0.974     599       10
      g6   shared    timing14     0.257   0.058  0.170  0.237    0.180     599       10
      g6   shared       meta3     0.596   0.010  0.546  0.626    0.568     599       10
      g6   shared  invariant3     0.345   0.009  0.299  0.374    0.278     599       10
 laptopA   shared       all35     0.908   0.008  0.893  0.938    0.908     600       10
 laptopA   shared      size21     0.963   0.003  0.947  0.977    0.963     600       10
 laptopA   shared    timing14     0.672   0.010  0.648  0.725    0.650     600       10
 laptopA   shared       meta3     0.713   0.006  0.677  0.743    0.707     600       10
 laptopA   shared  invariant3     0.480   0.009  0.445  0.527    0.470     600       10
```

## E7 hardware probe (label = hardware type)

```
feature_set                           mode  acc_mean  chance
      all35 pooled CV (session-confounded)     0.942   0.125
     size21 pooled CV (session-confounded)     0.126   0.125
   timing14 pooled CV (session-confounded)     0.932   0.125
      meta3 pooled CV (session-confounded)     0.516   0.125
 invariant3 pooled CV (session-confounded)     0.672   0.125
```

## E8 LOHO after unlabelled per-run calibration (prompt-disjoint)

```
calibration held_out feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     zscore      c6g       all35     0.880   0.008  0.840  0.895    0.862     599       10
     zscore      c6g    timing14     0.811   0.004  0.781  0.841    0.774     599       10
     zscore      c6i       all35     0.995   0.001  0.988  1.000    0.995     599       10
     zscore      c6i    timing14     0.926   0.005  0.908  0.947    0.925     599       10
     zscore      c7a       all35     0.999   0.001  0.995  1.000    0.999     599       10
     zscore      c7a    timing14     0.889   0.011  0.871  0.920    0.880     599       10
     zscore      c7g       all35     0.847   0.003  0.818  0.873    0.825     598       10
     zscore      c7g    timing14     0.535   0.007  0.502  0.584    0.483     598       10
     zscore      c7i       all35     0.997   0.001  0.992  1.000    0.997     600       10
     zscore      c7i    timing14     0.774   0.004  0.737  0.807    0.741     600       10
     zscore       g5       all35     0.981   0.003  0.967  0.990    0.981     600       10
     zscore       g5    timing14     0.540   0.004  0.502  0.583    0.511     600       10
     zscore       g6       all35     0.997   0.001  0.995  1.000    0.997     599       10
     zscore       g6    timing14     0.656   0.012  0.626  0.698    0.651     599       10
     zscore  laptopA       all35     0.992   0.001  0.985  0.998    0.991     600       10
     zscore  laptopA    timing14     0.854   0.004  0.823  0.882    0.852     600       10
 median_ipt      c6g       all35     0.850   0.001  0.821  0.878    0.814     599       10
 median_ipt      c6g    timing14     0.639   0.005  0.606  0.683    0.630     599       10
 median_ipt      c6i       all35     1.000   0.001  1.000  1.000    1.000     599       10
 median_ipt      c6i    timing14     0.874   0.003  0.843  0.900    0.858     599       10
 median_ipt      c7a       all35     0.930   0.006  0.902  0.947    0.926     599       10
 median_ipt      c7a    timing14     0.830   0.011  0.786  0.848    0.804     599       10
 median_ipt      c7g       all35     0.884   0.009  0.844  0.900    0.870     598       10
 median_ipt      c7g    timing14     0.398   0.020  0.366  0.445    0.321     598       10
 median_ipt      c7i       all35     0.937   0.007  0.907  0.950    0.936     600       10
 median_ipt      c7i    timing14     0.649   0.008  0.602  0.678    0.592     600       10
 median_ipt       g5       all35     0.994   0.001  0.987  0.998    0.994     600       10
 median_ipt       g5    timing14     0.657   0.003  0.617  0.690    0.598     600       10
 median_ipt       g6       all35     1.000   0.000  1.000  1.000    1.000     599       10
 median_ipt       g6    timing14     0.950   0.005  0.938  0.972    0.950     599       10
 median_ipt  laptopA       all35     0.982   0.001  0.972  0.993    0.982     600       10
 median_ipt  laptopA    timing14     0.818   0.004  0.788  0.848    0.810     600       10
```
