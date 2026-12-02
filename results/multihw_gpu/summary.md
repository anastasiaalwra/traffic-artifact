# Multi-hardware evaluation

Runs: c6g_r1, c6g_r2, c6i_r1, c6i_r2, c7a_r1, c7a_r2, c7g_r1, c7g_r2, c7i_r1, c7i_r2, g5_r1, g5_r2, g6_r1, g6_r2, laptopA  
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
 c6g_r2       all35     0.990   0.001  0.982  0.997    0.990     598       10
 c6g_r2      size21     0.932   0.004  0.906  0.946    0.932     598       10
 c6g_r2    timing14     0.968   0.001  0.952  0.980    0.968     598       10
 c6g_r2       meta3     0.776   0.004  0.742  0.809    0.775     598       10
 c6g_r2  invariant3     0.851   0.004  0.828  0.883    0.850     598       10
 c6i_r1       all35     0.998   0.001  0.988  1.000    0.998     599       10
 c6i_r1      size21     0.921   0.005  0.900  0.943    0.921     599       10
 c6i_r1    timing14     0.963   0.002  0.950  0.978    0.963     599       10
 c6i_r1       meta3     0.895   0.005  0.875  0.925    0.895     599       10
 c6i_r1  invariant3     0.679   0.003  0.641  0.718    0.678     599       10
 c6i_r2       all35     0.993   0.001  0.983  0.998    0.993     599       10
 c6i_r2      size21     0.916   0.002  0.886  0.933    0.916     599       10
 c6i_r2    timing14     0.957   0.002  0.937  0.972    0.957     599       10
 c6i_r2       meta3     0.890   0.004  0.861  0.913    0.891     599       10
 c6i_r2  invariant3     0.688   0.004  0.651  0.721    0.690     599       10
 c7a_r1       all35     0.998   0.001  0.992  1.000    0.998     599       10
 c7a_r1      size21     0.918   0.004  0.900  0.943    0.918     599       10
 c7a_r1    timing14     0.992   0.001  0.983  0.998    0.992     599       10
 c7a_r1       meta3     0.898   0.003  0.876  0.928    0.899     599       10
 c7a_r1  invariant3     0.862   0.004  0.831  0.887    0.861     599       10
 c7a_r2       all35     0.999   0.001  0.993  1.000    0.999     599       10
 c7a_r2      size21     0.922   0.003  0.900  0.943    0.922     599       10
 c7a_r2    timing14     0.990   0.001  0.978  0.995    0.990     599       10
 c7a_r2       meta3     0.914   0.004  0.893  0.938    0.914     599       10
 c7a_r2  invariant3     0.858   0.003  0.825  0.880    0.858     599       10
 c7g_r1       all35     0.994   0.001  0.987  1.000    0.994     598       10
 c7g_r1      size21     0.921   0.003  0.900  0.943    0.921     598       10
 c7g_r1    timing14     0.987   0.002  0.973  0.993    0.987     598       10
 c7g_r1       meta3     0.661   0.002  0.619  0.696    0.658     598       10
 c7g_r1  invariant3     0.936   0.002  0.915  0.953    0.936     598       10
 c7g_r2       all35     0.986   0.001  0.975  0.993    0.986     599       10
 c7g_r2      size21     0.924   0.003  0.902  0.943    0.924     599       10
 c7g_r2    timing14     0.973   0.002  0.958  0.985    0.973     599       10
 c7g_r2       meta3     0.675   0.003  0.639  0.715    0.677     599       10
 c7g_r2  invariant3     0.929   0.002  0.908  0.948    0.928     599       10
 c7i_r1       all35     0.997   0.000  0.992  1.000    0.997     600       10
 c7i_r1      size21     0.911   0.005  0.885  0.930    0.911     600       10
 c7i_r1    timing14     0.979   0.003  0.963  0.987    0.979     600       10
 c7i_r1       meta3     0.884   0.003  0.862  0.913    0.884     600       10
 c7i_r1  invariant3     0.779   0.004  0.745  0.810    0.778     600       10
 c7i_r2       all35     0.998   0.001  0.992  1.000    0.998     598       10
 c7i_r2      size21     0.918   0.003  0.893  0.940    0.917     598       10
 c7i_r2    timing14     0.951   0.003  0.930  0.965    0.951     598       10
 c7i_r2       meta3     0.858   0.005  0.831  0.885    0.858     598       10
 c7i_r2  invariant3     0.726   0.005  0.692  0.761    0.724     598       10
  g5_r1       all35     0.997   0.001  0.992  1.000    0.997     600       10
  g5_r1      size21     0.917   0.003  0.890  0.935    0.917     600       10
  g5_r1    timing14     0.985   0.001  0.973  0.992    0.985     600       10
  g5_r1       meta3     0.842   0.002  0.815  0.872    0.843     600       10
  g5_r1  invariant3     0.792   0.003  0.760  0.825    0.792     600       10
  g5_r2       all35     0.998   0.001  0.995  1.000    0.998     599       10
  g5_r2      size21     0.911   0.003  0.883  0.930    0.911     599       10
  g5_r2    timing14     0.991   0.001  0.983  0.998    0.991     599       10
  g5_r2       meta3     0.877   0.004  0.851  0.902    0.877     599       10
  g5_r2  invariant3     0.814   0.003  0.783  0.846    0.812     599       10
  g6_r1       all35     1.000   0.000  1.000  1.000    1.000     599       10
  g6_r1      size21     0.936   0.003  0.915  0.953    0.936     599       10
  g6_r1    timing14     0.999   0.001  0.995  1.000    0.999     599       10
  g6_r1       meta3     0.853   0.005  0.816  0.873    0.853     599       10
  g6_r1  invariant3     0.758   0.004  0.725  0.788    0.760     599       10
  g6_r2       all35     1.000   0.000  1.000  1.000    1.000     599       10
  g6_r2      size21     0.944   0.004  0.927  0.963    0.944     599       10
  g6_r2    timing14     0.998   0.000  0.995  1.000    0.998     599       10
  g6_r2       meta3     0.891   0.002  0.870  0.920    0.892     599       10
  g6_r2  invariant3     0.814   0.004  0.781  0.845    0.815     599       10
laptopA       all35     0.990   0.001  0.982  0.997    0.990     600       10
laptopA      size21     0.927   0.004  0.910  0.950    0.927     600       10
laptopA    timing14     0.941   0.002  0.922  0.960    0.941     600       10
laptopA       meta3     0.875   0.004  0.850  0.902    0.875     600       10
laptopA  invariant3     0.725   0.004  0.687  0.762    0.725     600       10
```

## E2 same hardware, new session (prompt-disjoint)

```
 hw  train   test feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
c6g c6g_r1 c6g_r2       all35     0.991   0.001  0.983  0.998    0.991     598       10
c6g c6g_r1 c6g_r2      size21     0.910   0.002  0.886  0.931    0.911     598       10
c6g c6g_r1 c6g_r2    timing14     0.970   0.001  0.955  0.983    0.970     598       10
c6g c6g_r1 c6g_r2       meta3     0.753   0.004  0.717  0.786    0.752     598       10
c6g c6g_r1 c6g_r2  invariant3     0.870   0.004  0.848  0.900    0.869     598       10
c6g c6g_r2 c6g_r1       all35     0.996   0.002  0.988  1.000    0.996     599       10
c6g c6g_r2 c6g_r1      size21     0.929   0.004  0.912  0.952    0.929     599       10
c6g c6g_r2 c6g_r1    timing14     0.964   0.002  0.947  0.978    0.964     599       10
c6g c6g_r2 c6g_r1       meta3     0.755   0.004  0.721  0.791    0.755     599       10
c6g c6g_r2 c6g_r1  invariant3     0.887   0.005  0.873  0.922    0.888     599       10
c6i c6i_r1 c6i_r2       all35     0.747   0.011  0.698  0.770    0.738     599       10
c6i c6i_r1 c6i_r2      size21     0.931   0.004  0.910  0.952    0.931     599       10
c6i c6i_r1 c6i_r2    timing14     0.537   0.009  0.499  0.576    0.512     599       10
c6i c6i_r1 c6i_r2       meta3     0.776   0.003  0.743  0.808    0.774     599       10
c6i c6i_r1 c6i_r2  invariant3     0.536   0.005  0.501  0.578    0.522     599       10
c6i c6i_r2 c6i_r1       all35     0.826   0.008  0.790  0.851    0.825     599       10
c6i c6i_r2 c6i_r1      size21     0.925   0.003  0.905  0.947    0.925     599       10
c6i c6i_r2 c6i_r1    timing14     0.607   0.004  0.563  0.639    0.578     599       10
c6i c6i_r2 c6i_r1       meta3     0.823   0.006  0.786  0.848    0.823     599       10
c6i c6i_r2 c6i_r1  invariant3     0.521   0.005  0.482  0.561    0.516     599       10
c7a c7a_r1 c7a_r2       all35     0.997   0.001  0.992  1.000    0.997     599       10
c7a c7a_r1 c7a_r2      size21     0.932   0.003  0.913  0.952    0.932     599       10
c7a c7a_r1 c7a_r2    timing14     0.986   0.002  0.975  0.993    0.986     599       10
c7a c7a_r1 c7a_r2       meta3     0.896   0.005  0.878  0.927    0.897     599       10
c7a c7a_r1 c7a_r2  invariant3     0.625   0.005  0.583  0.661    0.604     599       10
c7a c7a_r2 c7a_r1       all35     0.996   0.002  0.988  1.000    0.996     599       10
c7a c7a_r2 c7a_r1      size21     0.931   0.003  0.918  0.955    0.931     599       10
c7a c7a_r2 c7a_r1    timing14     0.989   0.002  0.977  0.995    0.989     599       10
c7a c7a_r2 c7a_r1       meta3     0.911   0.003  0.886  0.933    0.911     599       10
c7a c7a_r2 c7a_r1  invariant3     0.664   0.007  0.628  0.705    0.660     599       10
c7g c7g_r1 c7g_r2       all35     0.974   0.003  0.963  0.988    0.974     599       10
c7g c7g_r1 c7g_r2      size21     0.922   0.003  0.898  0.940    0.922     599       10
c7g c7g_r1 c7g_r2    timing14     0.958   0.001  0.940  0.973    0.958     599       10
c7g c7g_r1 c7g_r2       meta3     0.672   0.006  0.636  0.710    0.670     599       10
c7g c7g_r1 c7g_r2  invariant3     0.929   0.002  0.908  0.947    0.928     599       10
c7g c7g_r2 c7g_r1       all35     0.982   0.002  0.967  0.990    0.982     598       10
c7g c7g_r2 c7g_r1      size21     0.934   0.004  0.910  0.950    0.934     598       10
c7g c7g_r2 c7g_r1    timing14     0.941   0.002  0.921  0.960    0.939     598       10
c7g c7g_r2 c7g_r1       meta3     0.651   0.006  0.614  0.687    0.655     598       10
c7g c7g_r2 c7g_r1  invariant3     0.936   0.002  0.915  0.953    0.935     598       10
c7i c7i_r1 c7i_r2       all35     0.956   0.003  0.938  0.972    0.954     598       10
c7i c7i_r1 c7i_r2      size21     0.915   0.004  0.888  0.933    0.915     598       10
c7i c7i_r1 c7i_r2    timing14     0.876   0.013  0.858  0.910    0.874     598       10
c7i c7i_r1 c7i_r2       meta3     0.851   0.004  0.819  0.880    0.850     598       10
c7i c7i_r1 c7i_r2  invariant3     0.640   0.005  0.607  0.684    0.638     598       10
c7i c7i_r2 c7i_r1       all35     0.985   0.002  0.977  0.995    0.985     600       10
c7i c7i_r2 c7i_r1      size21     0.929   0.003  0.907  0.947    0.929     600       10
c7i c7i_r2 c7i_r1    timing14     0.885   0.009  0.852  0.905    0.882     600       10
c7i c7i_r2 c7i_r1       meta3     0.890   0.004  0.867  0.913    0.891     600       10
c7i c7i_r2 c7i_r1  invariant3     0.625   0.005  0.592  0.667    0.631     600       10
 g5  g5_r1  g5_r2       all35     0.997   0.001  0.992  1.000    0.997     599       10
 g5  g5_r1  g5_r2      size21     0.916   0.004  0.893  0.937    0.916     599       10
 g5  g5_r1  g5_r2    timing14     0.994   0.002  0.992  1.000    0.994     599       10
 g5  g5_r1  g5_r2       meta3     0.885   0.003  0.853  0.905    0.885     599       10
 g5  g5_r1  g5_r2  invariant3     0.818   0.006  0.783  0.843    0.818     599       10
 g5  g5_r2  g5_r1       all35     1.000   0.000  1.000  1.000    1.000     600       10
 g5  g5_r2  g5_r1      size21     0.927   0.003  0.902  0.943    0.927     600       10
 g5  g5_r2  g5_r1    timing14     0.967   0.003  0.952  0.980    0.967     600       10
 g5  g5_r2  g5_r1       meta3     0.865   0.004  0.843  0.897    0.865     600       10
 g5  g5_r2  g5_r1  invariant3     0.774   0.005  0.735  0.798    0.772     600       10
 g6  g6_r1  g6_r2       all35     1.000   0.000  1.000  1.000    1.000     599       10
 g6  g6_r1  g6_r2      size21     0.931   0.004  0.918  0.955    0.931     599       10
 g6  g6_r1  g6_r2    timing14     1.000   0.000  1.000  1.000    1.000     599       10
 g6  g6_r1  g6_r2       meta3     0.893   0.004  0.863  0.917    0.894     599       10
 g6  g6_r1  g6_r2  invariant3     0.784   0.003  0.750  0.815    0.785     599       10
 g6  g6_r2  g6_r1       all35     0.995   0.001  0.988  1.000    0.995     599       10
 g6  g6_r2  g6_r1      size21     0.933   0.003  0.908  0.950    0.932     599       10
 g6  g6_r2  g6_r1    timing14     0.995   0.000  0.988  1.000    0.995     599       10
 g6  g6_r2  g6_r1       meta3     0.868   0.004  0.845  0.896    0.868     599       10
 g6  g6_r2  g6_r1  invariant3     0.741   0.004  0.701  0.770    0.742     599       10
```

## E3 pairwise hardware transfer

```
train_hw test_hw  prompts feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     c6g     c6i disjoint       all35     0.188   0.001  0.166  0.210    0.105    1198       10
     c6g     c6i disjoint      size21     0.933   0.001  0.917  0.946    0.932    1198       10
     c6g     c6i disjoint    timing14     0.186   0.000  0.165  0.210    0.101    1198       10
     c6g     c6i disjoint       meta3     0.315   0.002  0.288  0.343    0.240    1198       10
     c6g     c6i disjoint  invariant3     0.338   0.005  0.317  0.374    0.282    1198       10
     c6g     c7a disjoint       all35     0.676   0.001  0.648  0.702    0.586    1198       10
     c6g     c7a disjoint      size21     0.935   0.003  0.919  0.947    0.935    1198       10
     c6g     c7a disjoint    timing14     0.445   0.019  0.416  0.477    0.367    1198       10
     c6g     c7a disjoint       meta3     0.557   0.003  0.526  0.580    0.541    1198       10
     c6g     c7a disjoint  invariant3     0.365   0.002  0.336  0.392    0.303    1198       10
     c6g     c7g disjoint       all35     0.437   0.016  0.401  0.455    0.388    1197       10
     c6g     c7g disjoint      size21     0.937   0.002  0.921  0.948    0.937    1197       10
     c6g     c7g disjoint    timing14     0.217   0.002  0.190  0.237    0.126    1197       10
     c6g     c7g disjoint       meta3     0.534   0.004  0.503  0.561    0.511    1197       10
     c6g     c7g disjoint  invariant3     0.351   0.006  0.320  0.374    0.311    1197       10
     c6g     c7i disjoint       all35     0.186   0.001  0.164  0.208    0.102    1198       10
     c6g     c7i disjoint      size21     0.928   0.002  0.913  0.942    0.928    1198       10
     c6g     c7i disjoint    timing14     0.185   0.000  0.164  0.208    0.101    1198       10
     c6g     c7i disjoint       meta3     0.319   0.004  0.291  0.345    0.236    1198       10
     c6g     c7i disjoint  invariant3     0.330   0.007  0.292  0.347    0.282    1198       10
     c6g      g5 disjoint       all35     0.207   0.004  0.182  0.229    0.120    1199       10
     c6g      g5 disjoint      size21     0.930   0.002  0.910  0.942    0.930    1199       10
     c6g      g5 disjoint    timing14     0.189   0.000  0.167  0.213    0.084    1199       10
     c6g      g5 disjoint       meta3     0.215   0.002  0.187  0.236    0.133    1199       10
     c6g      g5 disjoint  invariant3     0.259   0.002  0.233  0.284    0.204    1199       10
     c6g      g6 disjoint       all35     0.208   0.005  0.185  0.230    0.121    1198       10
     c6g      g6 disjoint      size21     0.946   0.003  0.928  0.955    0.946    1198       10
     c6g      g6 disjoint    timing14     0.195   0.001  0.174  0.219    0.094    1198       10
     c6g      g6 disjoint       meta3     0.218   0.003  0.190  0.237    0.136    1198       10
     c6g      g6 disjoint  invariant3     0.295   0.001  0.265  0.318    0.199    1198       10
     c6g laptopA disjoint       all35     0.185   0.000  0.157  0.218    0.099     600       10
     c6g laptopA disjoint      size21     0.944   0.003  0.923  0.962    0.944     600       10
     c6g laptopA disjoint    timing14     0.185   0.000  0.157  0.218    0.099     600       10
     c6g laptopA disjoint       meta3     0.307   0.002  0.268  0.343    0.221     600       10
     c6g laptopA disjoint  invariant3     0.331   0.006  0.293  0.370    0.267     600       10
     c6i     c6g disjoint       all35     0.361   0.000  0.335  0.388    0.248    1197       10
     c6i     c6g disjoint      size21     0.936   0.003  0.918  0.947    0.937    1197       10
     c6i     c6g disjoint    timing14     0.193   0.000  0.168  0.217    0.104    1197       10
     c6i     c6g disjoint       meta3     0.251   0.003  0.228  0.278    0.184    1197       10
     c6i     c6g disjoint  invariant3     0.517   0.009  0.501  0.559    0.523    1197       10
     c6i     c7a disjoint       all35     0.369   0.001  0.341  0.396    0.273    1198       10
     c6i     c7a disjoint      size21     0.930   0.003  0.922  0.950    0.930    1198       10
     c6i     c7a disjoint    timing14     0.197   0.001  0.174  0.220    0.144    1198       10
     c6i     c7a disjoint       meta3     0.375   0.004  0.351  0.405    0.328    1198       10
     c6i     c7a disjoint  invariant3     0.340   0.007  0.319  0.371    0.315    1198       10
     c6i     c7g disjoint       all35     0.362   0.001  0.336  0.388    0.233    1197       10
     c6i     c7g disjoint      size21     0.933   0.002  0.920  0.949    0.933    1197       10
     c6i     c7g disjoint    timing14     0.196   0.000  0.174  0.219    0.109    1197       10
     c6i     c7g disjoint       meta3     0.251   0.003  0.226  0.275    0.193    1197       10
     c6i     c7g disjoint  invariant3     0.392   0.008  0.358  0.416    0.374    1197       10
     c6i     c7i disjoint       all35     0.963   0.001  0.952  0.974    0.962    1198       10
     c6i     c7i disjoint      size21     0.924   0.002  0.912  0.942    0.924    1198       10
     c6i     c7i disjoint    timing14     0.746   0.002  0.720  0.769    0.705    1198       10
     c6i     c7i disjoint       meta3     0.860   0.002  0.840  0.880    0.861    1198       10
     c6i     c7i disjoint  invariant3     0.366   0.006  0.329  0.385    0.356    1198       10
     c6i      g5 disjoint       all35     0.362   0.001  0.332  0.389    0.233    1199       10
     c6i      g5 disjoint      size21     0.933   0.001  0.919  0.948    0.933    1199       10
     c6i      g5 disjoint    timing14     0.193   0.000  0.169  0.216    0.096    1199       10
     c6i      g5 disjoint       meta3     0.209   0.003  0.183  0.231    0.126    1199       10
     c6i      g5 disjoint  invariant3     0.309   0.006  0.282  0.332    0.248    1199       10
     c6i      g6 disjoint       all35     0.357   0.001  0.330  0.383    0.223    1198       10
     c6i      g6 disjoint      size21     0.949   0.002  0.932  0.959    0.949    1198       10
     c6i      g6 disjoint    timing14     0.188   0.000  0.165  0.210    0.087    1198       10
     c6i      g6 disjoint       meta3     0.202   0.003  0.178  0.223    0.113    1198       10
     c6i      g6 disjoint  invariant3     0.231   0.003  0.205  0.250    0.145    1198       10
     c6i laptopA disjoint       all35     0.918   0.002  0.893  0.937    0.917     600       10
     c6i laptopA disjoint      size21     0.937   0.003  0.913  0.953    0.937     600       10
     c6i laptopA disjoint    timing14     0.710   0.005  0.673  0.743    0.694     600       10
     c6i laptopA disjoint       meta3     0.799   0.004  0.768  0.830    0.795     600       10
     c6i laptopA disjoint  invariant3     0.453   0.005  0.422  0.500    0.435     600       10
     c7a     c6g disjoint       all35     0.361   0.002  0.331  0.386    0.290    1197       10
     c7a     c6g disjoint      size21     0.932   0.003  0.921  0.949    0.932    1197       10
     c7a     c6g disjoint    timing14     0.329   0.005  0.300  0.355    0.257    1197       10
     c7a     c6g disjoint       meta3     0.428   0.003  0.403  0.459    0.351    1197       10
     c7a     c6g disjoint  invariant3     0.510   0.004  0.492  0.546    0.485    1197       10
     c7a     c6i disjoint       all35     0.353   0.013  0.320  0.373    0.307    1198       10
     c7a     c6i disjoint      size21     0.933   0.002  0.918  0.947    0.933    1198       10
     c7a     c6i disjoint    timing14     0.231   0.002  0.206  0.256    0.166    1198       10
     c7a     c6i disjoint       meta3     0.395   0.003  0.369  0.426    0.353    1198       10
     c7a     c6i disjoint  invariant3     0.268   0.004  0.246  0.296    0.207    1198       10
     c7a     c7g disjoint       all35     0.378   0.002  0.346  0.401    0.312    1197       10
     c7a     c7g disjoint      size21     0.942   0.002  0.928  0.956    0.942    1197       10
     c7a     c7g disjoint    timing14     0.257   0.004  0.236  0.285    0.205    1197       10
     c7a     c7g disjoint       meta3     0.382   0.004  0.353  0.407    0.325    1197       10
     c7a     c7g disjoint  invariant3     0.166   0.004  0.148  0.188    0.108    1197       10
     c7a     c7i disjoint       all35     0.188   0.001  0.167  0.210    0.101    1198       10
     c7a     c7i disjoint      size21     0.926   0.001  0.913  0.942    0.926    1198       10
     c7a     c7i disjoint    timing14     0.188   0.000  0.168  0.212    0.102    1198       10
     c7a     c7i disjoint       meta3     0.337   0.003  0.313  0.367    0.268    1198       10
     c7a     c7i disjoint  invariant3     0.286   0.003  0.260  0.312    0.221    1198       10
     c7a      g5 disjoint       all35     0.199   0.001  0.173  0.220    0.107    1199       10
     c7a      g5 disjoint      size21     0.936   0.002  0.921  0.950    0.936    1199       10
     c7a      g5 disjoint    timing14     0.196   0.000  0.172  0.219    0.102    1199       10
     c7a      g5 disjoint       meta3     0.202   0.001  0.178  0.226    0.117    1199       10
     c7a      g5 disjoint  invariant3     0.314   0.003  0.291  0.346    0.288    1199       10
     c7a      g6 disjoint       all35     0.192   0.000  0.169  0.215    0.096    1198       10
     c7a      g6 disjoint      size21     0.953   0.002  0.942  0.964    0.953    1198       10
     c7a      g6 disjoint    timing14     0.190   0.001  0.168  0.212    0.092    1198       10
     c7a      g6 disjoint       meta3     0.208   0.001  0.186  0.231    0.126    1198       10
     c7a      g6 disjoint  invariant3     0.248   0.003  0.225  0.270    0.161    1198       10
     c7a laptopA disjoint       all35     0.201   0.009  0.165  0.227    0.117     600       10
     c7a laptopA disjoint      size21     0.923   0.004  0.905  0.950    0.922     600       10
     c7a laptopA disjoint    timing14     0.185   0.000  0.157  0.218    0.099     600       10
     c7a laptopA disjoint       meta3     0.332   0.004  0.298  0.378    0.243     600       10
     c7a laptopA disjoint  invariant3     0.248   0.006  0.212  0.287    0.189     600       10
     c7g     c6g disjoint       all35     0.818   0.015  0.766  0.812    0.798    1197       10
     c7g     c6g disjoint      size21     0.939   0.002  0.924  0.951    0.939    1197       10
     c7g     c6g disjoint    timing14     0.309   0.003  0.285  0.336    0.196    1197       10
     c7g     c6g disjoint       meta3     0.658   0.003  0.632  0.688    0.653    1197       10
     c7g     c6g disjoint  invariant3     0.391   0.009  0.360  0.415    0.339    1197       10
     c7g     c6i disjoint       all35     0.380   0.003  0.352  0.407    0.273    1198       10
     c7g     c6i disjoint      size21     0.929   0.001  0.914  0.943    0.928    1198       10
     c7g     c6i disjoint    timing14     0.187   0.001  0.165  0.209    0.092    1198       10
     c7g     c6i disjoint       meta3     0.389   0.003  0.364  0.420    0.337    1198       10
     c7g     c6i disjoint  invariant3     0.332   0.002  0.306  0.361    0.262    1198       10
     c7g     c7a disjoint       all35     0.213   0.006  0.184  0.229    0.176    1198       10
     c7g     c7a disjoint      size21     0.937   0.002  0.923  0.948    0.937    1198       10
     c7g     c7a disjoint    timing14     0.027   0.002  0.017  0.033    0.031    1198       10
     c7g     c7a disjoint       meta3     0.540   0.005  0.510  0.563    0.543    1198       10
     c7g     c7a disjoint  invariant3     0.288   0.007  0.260  0.311    0.174    1198       10
     c7g     c7i disjoint       all35     0.376   0.004  0.348  0.403    0.268    1198       10
     c7g     c7i disjoint      size21     0.927   0.002  0.907  0.936    0.927    1198       10
     c7g     c7i disjoint    timing14     0.185   0.000  0.164  0.209    0.090    1198       10
     c7g     c7i disjoint       meta3     0.390   0.003  0.370  0.423    0.324    1198       10
     c7g     c7i disjoint  invariant3     0.408   0.015  0.372  0.429    0.311    1198       10
     c7g      g5 disjoint       all35     0.354   0.002  0.329  0.384    0.217    1199       10
     c7g      g5 disjoint      size21     0.929   0.002  0.914  0.942    0.929    1199       10
     c7g      g5 disjoint    timing14     0.186   0.000  0.163  0.210    0.089    1199       10
     c7g      g5 disjoint       meta3     0.255   0.013  0.244  0.295    0.195    1199       10
     c7g      g5 disjoint  invariant3     0.271   0.005  0.244  0.294    0.188    1199       10
     c7g      g6 disjoint       all35     0.353   0.002  0.324  0.379    0.214    1198       10
     c7g      g6 disjoint      size21     0.949   0.002  0.937  0.962    0.949    1198       10
     c7g      g6 disjoint    timing14     0.184   0.001  0.162  0.206    0.087    1198       10
     c7g      g6 disjoint       meta3     0.260   0.012  0.247  0.301    0.197    1198       10
     c7g      g6 disjoint  invariant3     0.301   0.004  0.269  0.321    0.213    1198       10
     c7g laptopA disjoint       all35     0.374   0.004  0.342  0.418    0.255     600       10
     c7g laptopA disjoint      size21     0.936   0.003  0.918  0.958    0.936     600       10
     c7g laptopA disjoint    timing14     0.184   0.001  0.153  0.217    0.094     600       10
     c7g laptopA disjoint       meta3     0.408   0.004  0.375  0.453    0.340     600       10
     c7g laptopA disjoint  invariant3     0.323   0.007  0.278  0.355    0.252     600       10
     c7i     c6g disjoint       all35     0.355   0.007  0.305  0.359    0.223    1197       10
     c7i     c6g disjoint      size21     0.939   0.002  0.926  0.954    0.938    1197       10
     c7i     c6g disjoint    timing14     0.188   0.000  0.164  0.211    0.094    1197       10
     c7i     c6g disjoint       meta3     0.220   0.002  0.195  0.243    0.146    1197       10
     c7i     c6g disjoint  invariant3     0.461   0.016  0.437  0.489    0.395    1197       10
     c7i     c6i disjoint       all35     0.903   0.003  0.884  0.917    0.902    1198       10
     c7i     c6i disjoint      size21     0.929   0.002  0.917  0.944    0.929    1198       10
     c7i     c6i disjoint    timing14     0.619   0.005  0.598  0.653    0.586    1198       10
     c7i     c6i disjoint       meta3     0.865   0.003  0.846  0.885    0.865    1198       10
     c7i     c6i disjoint  invariant3     0.385   0.006  0.364  0.417    0.349    1198       10
     c7i     c7a disjoint       all35     0.353   0.007  0.305  0.359    0.258    1198       10
     c7i     c7a disjoint      size21     0.937   0.002  0.925  0.952    0.937    1198       10
     c7i     c7a disjoint    timing14     0.185   0.001  0.163  0.207    0.142    1198       10
     c7i     c7a disjoint       meta3     0.331   0.004  0.301  0.356    0.293    1198       10
     c7i     c7a disjoint  invariant3     0.361   0.015  0.306  0.360    0.303    1198       10
     c7i     c7g disjoint       all35     0.356   0.006  0.312  0.365    0.224    1197       10
     c7i     c7g disjoint      size21     0.941   0.001  0.927  0.954    0.941    1197       10
     c7i     c7g disjoint    timing14     0.187   0.000  0.165  0.210    0.093    1197       10
     c7i     c7g disjoint       meta3     0.232   0.004  0.207  0.254    0.165    1197       10
     c7i     c7g disjoint  invariant3     0.452   0.006  0.427  0.485    0.387    1197       10
     c7i      g5 disjoint       all35     0.298   0.054  0.210  0.260    0.176    1199       10
     c7i      g5 disjoint      size21     0.936   0.002  0.917  0.946    0.935    1199       10
     c7i      g5 disjoint    timing14     0.186   0.000  0.163  0.210    0.083    1199       10
     c7i      g5 disjoint       meta3     0.202   0.003  0.178  0.225    0.113    1199       10
     c7i      g5 disjoint  invariant3     0.302   0.003  0.272  0.324    0.216    1199       10
     c7i      g6 disjoint       all35     0.294   0.057  0.201  0.250    0.171    1198       10
     c7i      g6 disjoint      size21     0.945   0.002  0.935  0.960    0.945    1198       10
     c7i      g6 disjoint    timing14     0.184   0.000  0.161  0.206    0.079    1198       10
     c7i      g6 disjoint       meta3     0.204   0.002  0.179  0.226    0.116    1198       10
     c7i      g6 disjoint  invariant3     0.286   0.003  0.260  0.311    0.191    1198       10
     c7i laptopA disjoint       all35     0.961   0.002  0.945  0.977    0.961     600       10
     c7i laptopA disjoint      size21     0.942   0.004  0.923  0.962    0.941     600       10
     c7i laptopA disjoint    timing14     0.717   0.005  0.682  0.755    0.673     600       10
     c7i laptopA disjoint       meta3     0.861   0.003  0.832  0.887    0.859     600       10
     c7i laptopA disjoint  invariant3     0.439   0.005  0.397  0.475    0.426     600       10
      g5     c6g disjoint       all35     0.201   0.022  0.200  0.246    0.107    1197       10
      g5     c6g disjoint      size21     0.932   0.001  0.916  0.944    0.933    1197       10
      g5     c6g disjoint    timing14     0.187   0.000  0.165  0.209    0.085    1197       10
      g5     c6g disjoint       meta3     0.301   0.001  0.274  0.328    0.225    1197       10
      g5     c6g disjoint  invariant3     0.227   0.021  0.182  0.230    0.208    1197       10
      g5     c6i disjoint       all35     0.203   0.024  0.204  0.251    0.109    1198       10
      g5     c6i disjoint      size21     0.931   0.002  0.917  0.945    0.931    1198       10
      g5     c6i disjoint    timing14     0.186   0.000  0.165  0.210    0.083    1198       10
      g5     c6i disjoint       meta3     0.297   0.002  0.271  0.324    0.219    1198       10
      g5     c6i disjoint  invariant3     0.301   0.014  0.265  0.315    0.258    1198       10
      g5     c7a disjoint       all35     0.199   0.024  0.196  0.244    0.103    1198       10
      g5     c7a disjoint      size21     0.941   0.001  0.929  0.954    0.941    1198       10
      g5     c7a disjoint    timing14     0.184   0.000  0.163  0.207    0.079    1198       10
      g5     c7a disjoint       meta3     0.296   0.001  0.273  0.324    0.220    1198       10
      g5     c7a disjoint  invariant3     0.370   0.004  0.338  0.393    0.362    1198       10
      g5     c7g disjoint       all35     0.200   0.021  0.200  0.249    0.102    1197       10
      g5     c7g disjoint      size21     0.936   0.003  0.921  0.950    0.937    1197       10
      g5     c7g disjoint    timing14     0.185   0.000  0.163  0.208    0.079    1197       10
      g5     c7g disjoint       meta3     0.301   0.002  0.274  0.330    0.223    1197       10
      g5     c7g disjoint  invariant3     0.258   0.021  0.219  0.267    0.223    1197       10
      g5     c7i disjoint       all35     0.205   0.026  0.206  0.252    0.111    1198       10
      g5     c7i disjoint      size21     0.923   0.003  0.906  0.936    0.923    1198       10
      g5     c7i disjoint    timing14     0.185   0.000  0.164  0.208    0.082    1198       10
      g5     c7i disjoint       meta3     0.302   0.002  0.279  0.331    0.227    1198       10
      g5     c7i disjoint  invariant3     0.142   0.014  0.128  0.167    0.144    1198       10
      g5      g6 disjoint       all35     0.684   0.000  0.658  0.710    0.631    1198       10
      g5      g6 disjoint      size21     0.947   0.002  0.937  0.961    0.947    1198       10
      g5      g6 disjoint    timing14     0.362   0.016  0.329  0.385    0.257    1198       10
      g5      g6 disjoint       meta3     0.639   0.004  0.612  0.664    0.597    1198       10
      g5      g6 disjoint  invariant3     0.379   0.004  0.356  0.411    0.348    1198       10
      g5 laptopA disjoint       all35     0.202   0.024  0.198  0.262    0.108     600       10
      g5 laptopA disjoint      size21     0.936   0.004  0.918  0.958    0.936     600       10
      g5 laptopA disjoint    timing14     0.185   0.000  0.157  0.218    0.081     600       10
      g5 laptopA disjoint       meta3     0.302   0.002  0.268  0.345    0.222     600       10
      g5 laptopA disjoint  invariant3     0.183   0.013  0.148  0.210    0.170     600       10
      g6     c6g disjoint       all35     0.189   0.010  0.165  0.209    0.088    1197       10
      g6     c6g disjoint      size21     0.940   0.002  0.923  0.951    0.940    1197       10
      g6     c6g disjoint    timing14     0.185   0.000  0.164  0.207    0.080    1197       10
      g6     c6g disjoint       meta3     0.318   0.002  0.289  0.343    0.242    1197       10
      g6     c6g disjoint  invariant3     0.273   0.008  0.253  0.304    0.228    1197       10
      g6     c6i disjoint       all35     0.188   0.010  0.165  0.210    0.087    1198       10
      g6     c6i disjoint      size21     0.932   0.002  0.918  0.946    0.932    1198       10
      g6     c6i disjoint    timing14     0.184   0.000  0.164  0.208    0.080    1198       10
      g6     c6i disjoint       meta3     0.294   0.001  0.267  0.321    0.216    1198       10
      g6     c6i disjoint  invariant3     0.208   0.002  0.187  0.234    0.133    1198       10
      g6     c7a disjoint       all35     0.184   0.010  0.160  0.205    0.080    1198       10
      g6     c7a disjoint      size21     0.939   0.002  0.924  0.952    0.939    1198       10
      g6     c7a disjoint    timing14     0.180   0.000  0.159  0.204    0.073    1198       10
      g6     c7a disjoint       meta3     0.298   0.002  0.275  0.326    0.215    1198       10
      g6     c7a disjoint  invariant3     0.375   0.013  0.346  0.401    0.353    1198       10
      g6     c7g disjoint       all35     0.189   0.010  0.163  0.208    0.092    1197       10
      g6     c7g disjoint      size21     0.936   0.003  0.914  0.944    0.936    1197       10
      g6     c7g disjoint    timing14     0.185   0.000  0.163  0.208    0.075    1197       10
      g6     c7g disjoint       meta3     0.321   0.002  0.292  0.346    0.249    1197       10
      g6     c7g disjoint  invariant3     0.196   0.006  0.168  0.212    0.125    1197       10
      g6     c7i disjoint       all35     0.189   0.010  0.164  0.208    0.087    1198       10
      g6     c7i disjoint      size21     0.928   0.003  0.912  0.942    0.928    1198       10
      g6     c7i disjoint    timing14     0.185   0.000  0.164  0.208    0.082    1198       10
      g6     c7i disjoint       meta3     0.307   0.001  0.281  0.335    0.227    1198       10
      g6     c7i disjoint  invariant3     0.214   0.007  0.194  0.238    0.134    1198       10
      g6      g5 disjoint       all35     0.776   0.002  0.752  0.799    0.756    1199       10
      g6      g5 disjoint      size21     0.932   0.002  0.921  0.949    0.931    1199       10
      g6      g5 disjoint    timing14     0.441   0.002  0.413  0.467    0.335    1199       10
      g6      g5 disjoint       meta3     0.642   0.003  0.614  0.666    0.603    1199       10
      g6      g5 disjoint  invariant3     0.362   0.005  0.333  0.388    0.340    1199       10
      g6 laptopA disjoint       all35     0.187   0.010  0.157  0.218    0.085     600       10
      g6 laptopA disjoint      size21     0.941   0.002  0.920  0.960    0.940     600       10
      g6 laptopA disjoint    timing14     0.183   0.000  0.155  0.215    0.079     600       10
      g6 laptopA disjoint       meta3     0.301   0.003  0.265  0.338    0.217     600       10
      g6 laptopA disjoint  invariant3     0.202   0.004  0.170  0.235    0.121     600       10
 laptopA     c6g disjoint       all35     0.290   0.041  0.190  0.240    0.176    1197       10
 laptopA     c6g disjoint      size21     0.932   0.002  0.918  0.946    0.932    1197       10
 laptopA     c6g disjoint    timing14     0.188   0.000  0.164  0.211    0.095    1197       10
 laptopA     c6g disjoint       meta3     0.259   0.005  0.229  0.278    0.192    1197       10
 laptopA     c6g disjoint  invariant3     0.355   0.006  0.325  0.378    0.326    1197       10
 laptopA     c6i disjoint       all35     0.701   0.018  0.637  0.690    0.676    1198       10
 laptopA     c6i disjoint      size21     0.927   0.002  0.913  0.942    0.927    1198       10
 laptopA     c6i disjoint    timing14     0.473   0.002  0.442  0.498    0.413    1198       10
 laptopA     c6i disjoint       meta3     0.740   0.003  0.716  0.766    0.737    1198       10
 laptopA     c6i disjoint  invariant3     0.453   0.004  0.422  0.476    0.430    1198       10
 laptopA     c7a disjoint       all35     0.287   0.042  0.182  0.229    0.214    1198       10
 laptopA     c7a disjoint      size21     0.932   0.002  0.917  0.947    0.932    1198       10
 laptopA     c7a disjoint    timing14     0.184   0.000  0.161  0.206    0.139    1198       10
 laptopA     c7a disjoint       meta3     0.309   0.003  0.285  0.340    0.259    1198       10
 laptopA     c7a disjoint  invariant3     0.235   0.007  0.206  0.253    0.149    1198       10
 laptopA     c7g disjoint       all35     0.293   0.039  0.198  0.245    0.178    1197       10
 laptopA     c7g disjoint      size21     0.933   0.002  0.917  0.947    0.933    1197       10
 laptopA     c7g disjoint    timing14     0.187   0.000  0.165  0.210    0.086    1197       10
 laptopA     c7g disjoint       meta3     0.265   0.006  0.234  0.282    0.203    1197       10
 laptopA     c7g disjoint  invariant3     0.341   0.005  0.315  0.368    0.315    1197       10
 laptopA     c7i disjoint       all35     0.839   0.007  0.808  0.851    0.830    1198       10
 laptopA     c7i disjoint      size21     0.929   0.002  0.917  0.946    0.929    1198       10
 laptopA     c7i disjoint    timing14     0.570   0.006  0.541  0.596    0.509    1198       10
 laptopA     c7i disjoint       meta3     0.804   0.003  0.782  0.823    0.806    1198       10
 laptopA     c7i disjoint  invariant3     0.412   0.004  0.381  0.437    0.406    1198       10
 laptopA      g5 disjoint       all35     0.287   0.039  0.192  0.239    0.169    1199       10
 laptopA      g5 disjoint      size21     0.926   0.002  0.912  0.942    0.925    1199       10
 laptopA      g5 disjoint    timing14     0.186   0.000  0.163  0.210    0.083    1199       10
 laptopA      g5 disjoint       meta3     0.228   0.003  0.204  0.253    0.154    1199       10
 laptopA      g5 disjoint  invariant3     0.250   0.007  0.227  0.275    0.187    1199       10
 laptopA      g6 disjoint       all35     0.281   0.041  0.185  0.230    0.163    1198       10
 laptopA      g6 disjoint      size21     0.946   0.003  0.939  0.963    0.946    1198       10
 laptopA      g6 disjoint    timing14     0.184   0.000  0.161  0.206    0.079    1198       10
 laptopA      g6 disjoint       meta3     0.220   0.003  0.199  0.245    0.143    1198       10
 laptopA      g6 disjoint  invariant3     0.215   0.011  0.189  0.236    0.134    1198       10
     c6g     c6i   shared       all35     0.188   0.001  0.164  0.209    0.105    1198       10
     c6g     c6i   shared      size21     0.938   0.002  0.930  0.955    0.938    1198       10
     c6g     c6i   shared    timing14     0.186   0.000  0.164  0.208    0.101    1198       10
     c6g     c6i   shared       meta3     0.318   0.003  0.294  0.349    0.244    1198       10
     c6g     c6i   shared  invariant3     0.335   0.006  0.302  0.353    0.282    1198       10
     c6g     c7a   shared       all35     0.677   0.001  0.651  0.704    0.586    1198       10
     c6g     c7a   shared      size21     0.942   0.002  0.930  0.957    0.942    1198       10
     c6g     c7a   shared    timing14     0.436   0.019  0.425  0.484    0.355    1198       10
     c6g     c7a   shared       meta3     0.555   0.005  0.520  0.578    0.538    1198       10
     c6g     c7a   shared  invariant3     0.355   0.003  0.324  0.379    0.293    1198       10
     c6g     c7g   shared       all35     0.442   0.022  0.406  0.463    0.394    1197       10
     c6g     c7g   shared      size21     0.945   0.002  0.932  0.959    0.945    1197       10
     c6g     c7g   shared    timing14     0.216   0.001  0.190  0.236    0.123    1197       10
     c6g     c7g   shared       meta3     0.547   0.007  0.518  0.573    0.524    1197       10
     c6g     c7g   shared  invariant3     0.355   0.008  0.323  0.375    0.315    1197       10
     c6g     c7i   shared       all35     0.185   0.000  0.164  0.207    0.101    1198       10
     c6g     c7i   shared      size21     0.933   0.002  0.918  0.945    0.933    1198       10
     c6g     c7i   shared    timing14     0.185   0.000  0.164  0.207    0.101    1198       10
     c6g     c7i   shared       meta3     0.320   0.006  0.301  0.355    0.237    1198       10
     c6g     c7i   shared  invariant3     0.319   0.016  0.285  0.339    0.277    1198       10
     c6g      g5   shared       all35     0.206   0.006  0.183  0.229    0.119    1199       10
     c6g      g5   shared      size21     0.935   0.002  0.922  0.949    0.934    1199       10
     c6g      g5   shared    timing14     0.189   0.001  0.166  0.210    0.084    1199       10
     c6g      g5   shared       meta3     0.212   0.003  0.189  0.237    0.128    1199       10
     c6g      g5   shared  invariant3     0.261   0.001  0.240  0.288    0.207    1199       10
     c6g      g6   shared       all35     0.207   0.005  0.185  0.235    0.120    1198       10
     c6g      g6   shared      size21     0.954   0.002  0.943  0.967    0.954    1198       10
     c6g      g6   shared    timing14     0.195   0.002  0.173  0.219    0.094    1198       10
     c6g      g6   shared       meta3     0.211   0.005  0.184  0.230    0.124    1198       10
     c6g      g6   shared  invariant3     0.296   0.002  0.271  0.323    0.200    1198       10
     c6g laptopA   shared       all35     0.185   0.000  0.155  0.217    0.100     600       10
     c6g laptopA   shared      size21     0.951   0.002  0.937  0.970    0.951     600       10
     c6g laptopA   shared    timing14     0.185   0.000  0.155  0.217    0.099     600       10
     c6g laptopA   shared       meta3     0.308   0.002  0.273  0.345    0.221     600       10
     c6g laptopA   shared  invariant3     0.342   0.004  0.303  0.380    0.279     600       10
     c6i     c6g   shared       all35     0.361   0.000  0.333  0.387    0.248    1197       10
     c6i     c6g   shared      size21     0.946   0.002  0.936  0.959    0.946    1197       10
     c6i     c6g   shared    timing14     0.195   0.000  0.172  0.217    0.107    1197       10
     c6i     c6g   shared       meta3     0.236   0.005  0.213  0.261    0.165    1197       10
     c6i     c6g   shared  invariant3     0.541   0.017  0.528  0.586    0.547    1197       10
     c6i     c7a   shared       all35     0.369   0.001  0.341  0.396    0.272    1198       10
     c6i     c7a   shared      size21     0.936   0.002  0.922  0.950    0.936    1198       10
     c6i     c7a   shared    timing14     0.199   0.001  0.176  0.221    0.147    1198       10
     c6i     c7a   shared       meta3     0.373   0.008  0.346  0.404    0.326    1198       10
     c6i     c7a   shared  invariant3     0.338   0.008  0.302  0.356    0.313    1198       10
     c6i     c7g   shared       all35     0.363   0.001  0.333  0.389    0.234    1197       10
     c6i     c7g   shared      size21     0.941   0.002  0.930  0.957    0.942    1197       10
     c6i     c7g   shared    timing14     0.195   0.001  0.170  0.216    0.107    1197       10
     c6i     c7g   shared       meta3     0.237   0.005  0.211  0.262    0.173    1197       10
     c6i     c7g   shared  invariant3     0.398   0.013  0.370  0.428    0.377    1197       10
     c6i     c7i   shared       all35     0.963   0.002  0.947  0.970    0.962    1198       10
     c6i     c7i   shared      size21     0.935   0.002  0.922  0.950    0.935    1198       10
     c6i     c7i   shared    timing14     0.750   0.003  0.726  0.776    0.708    1198       10
     c6i     c7i   shared       meta3     0.869   0.002  0.846  0.885    0.869    1198       10
     c6i     c7i   shared  invariant3     0.368   0.009  0.344  0.397    0.354    1198       10
     c6i      g5   shared       all35     0.362   0.000  0.334  0.388    0.233    1199       10
     c6i      g5   shared      size21     0.940   0.003  0.927  0.953    0.940    1199       10
     c6i      g5   shared    timing14     0.193   0.000  0.170  0.216    0.098    1199       10
     c6i      g5   shared       meta3     0.208   0.001  0.184  0.230    0.123    1199       10
     c6i      g5   shared  invariant3     0.316   0.006  0.283  0.338    0.251    1199       10
     c6i      g6   shared       all35     0.357   0.000  0.330  0.384    0.224    1198       10
     c6i      g6   shared      size21     0.955   0.002  0.942  0.966    0.956    1198       10
     c6i      g6   shared    timing14     0.188   0.000  0.166  0.210    0.088    1198       10
     c6i      g6   shared       meta3     0.203   0.001  0.181  0.225    0.115    1198       10
     c6i      g6   shared  invariant3     0.224   0.008  0.188  0.232    0.133    1198       10
     c6i laptopA   shared       all35     0.920   0.001  0.897  0.937    0.919     600       10
     c6i laptopA   shared      size21     0.948   0.002  0.933  0.967    0.948     600       10
     c6i laptopA   shared    timing14     0.720   0.011  0.675  0.748    0.704     600       10
     c6i laptopA   shared       meta3     0.801   0.005  0.762  0.828    0.796     600       10
     c6i laptopA   shared  invariant3     0.453   0.011  0.403  0.485    0.430     600       10
     c7a     c6g   shared       all35     0.361   0.005  0.334  0.386    0.293    1197       10
     c7a     c6g   shared      size21     0.944   0.001  0.933  0.957    0.944    1197       10
     c7a     c6g   shared    timing14     0.329   0.007  0.311  0.362    0.257    1197       10
     c7a     c6g   shared       meta3     0.430   0.006  0.409  0.464    0.352    1197       10
     c7a     c6g   shared  invariant3     0.508   0.006  0.490  0.548    0.482    1197       10
     c7a     c6i   shared       all35     0.357   0.013  0.326  0.381    0.310    1198       10
     c7a     c6i   shared      size21     0.938   0.001  0.924  0.952    0.937    1198       10
     c7a     c6i   shared    timing14     0.233   0.003  0.213  0.263    0.169    1198       10
     c7a     c6i   shared       meta3     0.391   0.006  0.358  0.412    0.347    1198       10
     c7a     c6i   shared  invariant3     0.261   0.006  0.239  0.288    0.200    1198       10
     c7a     c7g   shared       all35     0.379   0.002  0.351  0.408    0.312    1197       10
     c7a     c7g   shared      size21     0.945   0.002  0.930  0.955    0.945    1197       10
     c7a     c7g   shared    timing14     0.259   0.004  0.230  0.281    0.208    1197       10
     c7a     c7g   shared       meta3     0.372   0.008  0.340  0.398    0.315    1197       10
     c7a     c7g   shared  invariant3     0.158   0.004  0.136  0.175    0.105    1197       10
     c7a     c7i   shared       all35     0.189   0.001  0.167  0.210    0.102    1198       10
     c7a     c7i   shared      size21     0.933   0.002  0.922  0.949    0.933    1198       10
     c7a     c7i   shared    timing14     0.190   0.001  0.169  0.212    0.104    1198       10
     c7a     c7i   shared       meta3     0.334   0.006  0.307  0.361    0.268    1198       10
     c7a     c7i   shared  invariant3     0.277   0.005  0.254  0.307    0.212    1198       10
     c7a      g5   shared       all35     0.201   0.000  0.178  0.224    0.111    1199       10
     c7a      g5   shared      size21     0.943   0.002  0.927  0.955    0.942    1199       10
     c7a      g5   shared    timing14     0.196   0.000  0.173  0.219    0.103    1199       10
     c7a      g5   shared       meta3     0.202   0.001  0.179  0.225    0.116    1199       10
     c7a      g5   shared  invariant3     0.317   0.004  0.285  0.337    0.289    1199       10
     c7a      g6   shared       all35     0.195   0.001  0.173  0.217    0.101    1198       10
     c7a      g6   shared      size21     0.959   0.002  0.947  0.968    0.958    1198       10
     c7a      g6   shared    timing14     0.190   0.000  0.168  0.212    0.092    1198       10
     c7a      g6   shared       meta3     0.204   0.001  0.182  0.226    0.120    1198       10
     c7a      g6   shared  invariant3     0.252   0.003  0.225  0.271    0.162    1198       10
     c7a laptopA   shared       all35     0.204   0.009  0.172  0.233    0.121     600       10
     c7a laptopA   shared      size21     0.940   0.003  0.920  0.958    0.939     600       10
     c7a laptopA   shared    timing14     0.185   0.000  0.155  0.217    0.099     600       10
     c7a laptopA   shared       meta3     0.331   0.003  0.292  0.368    0.243     600       10
     c7a laptopA   shared  invariant3     0.250   0.010  0.213  0.287    0.192     600       10
     c7g     c6g   shared       all35     0.816   0.032  0.754  0.802    0.784    1197       10
     c7g     c6g   shared      size21     0.949   0.001  0.937  0.961    0.949    1197       10
     c7g     c6g   shared    timing14     0.318   0.004  0.296  0.348    0.200    1197       10
     c7g     c6g   shared       meta3     0.682   0.004  0.652  0.708    0.677    1197       10
     c7g     c6g   shared  invariant3     0.396   0.009  0.350  0.406    0.344    1197       10
     c7g     c6i   shared       all35     0.382   0.007  0.351  0.406    0.275    1198       10
     c7g     c6i   shared      size21     0.937   0.002  0.924  0.950    0.937    1198       10
     c7g     c6i   shared    timing14     0.186   0.001  0.166  0.210    0.089    1198       10
     c7g     c6i   shared       meta3     0.399   0.006  0.382  0.436    0.347    1198       10
     c7g     c6i   shared  invariant3     0.332   0.004  0.299  0.351    0.262    1198       10
     c7g     c7a   shared       all35     0.210   0.007  0.184  0.231    0.173    1198       10
     c7g     c7a   shared      size21     0.946   0.002  0.931  0.957    0.947    1198       10
     c7g     c7a   shared    timing14     0.026   0.001  0.018  0.038    0.028    1198       10
     c7g     c7a   shared       meta3     0.545   0.007  0.508  0.565    0.550    1198       10
     c7g     c7a   shared  invariant3     0.290   0.005  0.256  0.309    0.178    1198       10
     c7g     c7i   shared       all35     0.376   0.005  0.346  0.402    0.268    1198       10
     c7g     c7i   shared      size21     0.931   0.002  0.920  0.947    0.931    1198       10
     c7g     c7i   shared    timing14     0.185   0.000  0.164  0.209    0.090    1198       10
     c7g     c7i   shared       meta3     0.397   0.004  0.375  0.428    0.330    1198       10
     c7g     c7i   shared  invariant3     0.401   0.013  0.357  0.411    0.303    1198       10
     c7g      g5   shared       all35     0.353   0.001  0.324  0.379    0.215    1199       10
     c7g      g5   shared      size21     0.935   0.002  0.923  0.951    0.935    1199       10
     c7g      g5   shared    timing14     0.186   0.000  0.163  0.209    0.089    1199       10
     c7g      g5   shared       meta3     0.246   0.022  0.211  0.259    0.179    1199       10
     c7g      g5   shared  invariant3     0.269   0.002  0.242  0.290    0.187    1199       10
     c7g      g6   shared       all35     0.352   0.001  0.326  0.379    0.212    1198       10
     c7g      g6   shared      size21     0.960   0.002  0.948  0.970    0.960    1198       10
     c7g      g6   shared    timing14     0.184   0.001  0.162  0.206    0.087    1198       10
     c7g      g6   shared       meta3     0.249   0.025  0.214  0.262    0.177    1198       10
     c7g      g6   shared  invariant3     0.308   0.009  0.269  0.321    0.222    1198       10
     c7g laptopA   shared       all35     0.382   0.006  0.337  0.417    0.263     600       10
     c7g laptopA   shared      size21     0.942   0.002  0.923  0.960    0.941     600       10
     c7g laptopA   shared    timing14     0.184   0.001  0.157  0.217    0.093     600       10
     c7g laptopA   shared       meta3     0.413   0.003  0.370  0.453    0.344     600       10
     c7g laptopA   shared  invariant3     0.315   0.006  0.265  0.343    0.243     600       10
     c7i     c6g   shared       all35     0.358   0.000  0.331  0.383    0.226    1197       10
     c7i     c6g   shared      size21     0.944   0.002  0.931  0.957    0.944    1197       10
     c7i     c6g   shared    timing14     0.188   0.000  0.167  0.211    0.094    1197       10
     c7i     c6g   shared       meta3     0.218   0.003  0.201  0.251    0.143    1197       10
     c7i     c6g   shared  invariant3     0.448   0.023  0.429  0.485    0.381    1197       10
     c7i     c6i   shared       all35     0.901   0.003  0.882  0.916    0.900    1198       10
     c7i     c6i   shared      size21     0.933   0.001  0.919  0.947    0.933    1198       10
     c7i     c6i   shared    timing14     0.615   0.007  0.588  0.640    0.582    1198       10
     c7i     c6i   shared       meta3     0.876   0.005  0.851  0.889    0.877    1198       10
     c7i     c6i   shared  invariant3     0.390   0.008  0.364  0.417    0.352    1198       10
     c7i     c7a   shared       all35     0.356   0.002  0.328  0.381    0.260    1198       10
     c7i     c7a   shared      size21     0.947   0.002  0.933  0.960    0.947    1198       10
     c7i     c7a   shared    timing14     0.187   0.001  0.166  0.208    0.145    1198       10
     c7i     c7a   shared       meta3     0.330   0.007  0.302  0.356    0.293    1198       10
     c7i     c7a   shared  invariant3     0.378   0.034  0.332  0.386    0.309    1198       10
     c7i     c7g   shared       all35     0.359   0.000  0.331  0.388    0.226    1197       10
     c7i     c7g   shared      size21     0.946   0.001  0.931  0.957    0.946    1197       10
     c7i     c7g   shared    timing14     0.186   0.000  0.164  0.208    0.092    1197       10
     c7i     c7g   shared       meta3     0.226   0.004  0.211  0.261    0.158    1197       10
     c7i     c7g   shared  invariant3     0.446   0.007  0.419  0.473    0.382    1197       10
     c7i      g5   shared       all35     0.316   0.064  0.171  0.215    0.188    1199       10
     c7i      g5   shared      size21     0.938   0.001  0.925  0.952    0.938    1199       10
     c7i      g5   shared    timing14     0.186   0.000  0.163  0.209    0.083    1199       10
     c7i      g5   shared       meta3     0.206   0.002  0.178  0.225    0.118    1199       10
     c7i      g5   shared  invariant3     0.304   0.005  0.274  0.327    0.220    1199       10
     c7i      g6   shared       all35     0.312   0.065  0.167  0.212    0.184    1198       10
     c7i      g6   shared      size21     0.956   0.002  0.940  0.964    0.956    1198       10
     c7i      g6   shared    timing14     0.184   0.000  0.162  0.205    0.079    1198       10
     c7i      g6   shared       meta3     0.206   0.002  0.186  0.233    0.120    1198       10
     c7i      g6   shared  invariant3     0.286   0.006  0.265  0.313    0.176    1198       10
     c7i laptopA   shared       all35     0.965   0.003  0.955  0.983    0.965     600       10
     c7i laptopA   shared      size21     0.949   0.003  0.927  0.963    0.949     600       10
     c7i laptopA   shared    timing14     0.730   0.010  0.705  0.772    0.684     600       10
     c7i laptopA   shared       meta3     0.875   0.004  0.848  0.902    0.873     600       10
     c7i laptopA   shared  invariant3     0.442   0.005  0.402  0.483    0.426     600       10
      g5     c6g   shared       all35     0.188   0.003  0.165  0.209    0.087    1197       10
      g5     c6g   shared      size21     0.943   0.003  0.936  0.960    0.944    1197       10
      g5     c6g   shared    timing14     0.187   0.000  0.165  0.209    0.085    1197       10
      g5     c6g   shared       meta3     0.304   0.005  0.273  0.325    0.227    1197       10
      g5     c6g   shared  invariant3     0.204   0.033  0.185  0.233    0.186    1197       10
      g5     c6i   shared       all35     0.189   0.009  0.164  0.208    0.088    1198       10
      g5     c6i   shared      size21     0.939   0.001  0.923  0.951    0.939    1198       10
      g5     c6i   shared    timing14     0.186   0.000  0.164  0.208    0.083    1198       10
      g5     c6i   shared       meta3     0.297   0.003  0.270  0.323    0.220    1198       10
      g5     c6i   shared  invariant3     0.283   0.013  0.265  0.316    0.231    1198       10
      g5     c7a   shared       all35     0.185   0.005  0.159  0.205    0.082    1198       10
      g5     c7a   shared      size21     0.947   0.001  0.935  0.961    0.948    1198       10
      g5     c7a   shared    timing14     0.184   0.000  0.159  0.205    0.079    1198       10
      g5     c7a   shared       meta3     0.299   0.003  0.271  0.324    0.223    1198       10
      g5     c7a   shared  invariant3     0.362   0.009  0.337  0.394    0.352    1198       10
      g5     c7g   shared       all35     0.186   0.002  0.164  0.207    0.086    1197       10
      g5     c7g   shared      size21     0.945   0.001  0.931  0.958    0.945    1197       10
      g5     c7g   shared    timing14     0.185   0.000  0.164  0.207    0.078    1197       10
      g5     c7g   shared       meta3     0.301   0.003  0.272  0.323    0.225    1197       10
      g5     c7g   shared  invariant3     0.245   0.044  0.232  0.282    0.209    1197       10
      g5     c7i   shared       all35     0.201   0.047  0.164  0.207    0.099    1198       10
      g5     c7i   shared      size21     0.929   0.002  0.914  0.943    0.929    1198       10
      g5     c7i   shared    timing14     0.185   0.000  0.164  0.207    0.082    1198       10
      g5     c7i   shared       meta3     0.300   0.004  0.271  0.323    0.225    1198       10
      g5     c7i   shared  invariant3     0.113   0.015  0.093  0.128    0.117    1198       10
      g5      g6   shared       all35     0.684   0.000  0.658  0.713    0.631    1198       10
      g5      g6   shared      size21     0.958   0.001  0.945  0.967    0.958    1198       10
      g5      g6   shared    timing14     0.363   0.030  0.328  0.381    0.254    1198       10
      g5      g6   shared       meta3     0.637   0.005  0.607  0.662    0.594    1198       10
      g5      g6   shared  invariant3     0.375   0.004  0.347  0.402    0.343    1198       10
      g5 laptopA   shared       all35     0.190   0.015  0.155  0.217    0.089     600       10
      g5 laptopA   shared      size21     0.944   0.003  0.927  0.965    0.944     600       10
      g5 laptopA   shared    timing14     0.185   0.000  0.155  0.217    0.081     600       10
      g5 laptopA   shared       meta3     0.298   0.004  0.260  0.335    0.217     600       10
      g5 laptopA   shared  invariant3     0.167   0.012  0.143  0.202    0.149     600       10
      g6     c6g   shared       all35     0.186   0.001  0.165  0.209    0.084    1197       10
      g6     c6g   shared      size21     0.947   0.002  0.933  0.959    0.947    1197       10
      g6     c6g   shared    timing14     0.185   0.000  0.162  0.206    0.080    1197       10
      g6     c6g   shared       meta3     0.316   0.005  0.292  0.344    0.239    1197       10
      g6     c6g   shared  invariant3     0.273   0.008  0.247  0.300    0.218    1197       10
      g6     c6i   shared       all35     0.185   0.001  0.164  0.208    0.082    1198       10
      g6     c6i   shared      size21     0.937   0.002  0.923  0.951    0.937    1198       10
      g6     c6i   shared    timing14     0.184   0.000  0.163  0.206    0.080    1198       10
      g6     c6i   shared       meta3     0.293   0.001  0.270  0.323    0.213    1198       10
      g6     c6i   shared  invariant3     0.210   0.004  0.188  0.236    0.133    1198       10
      g6     c7a   shared       all35     0.181   0.001  0.159  0.204    0.075    1198       10
      g6     c7a   shared      size21     0.944   0.002  0.928  0.956    0.944    1198       10
      g6     c7a   shared    timing14     0.180   0.000  0.157  0.201    0.073    1198       10
      g6     c7a   shared       meta3     0.300   0.002  0.276  0.330    0.219    1198       10
      g6     c7a   shared  invariant3     0.367   0.010  0.352  0.409    0.338    1198       10
      g6     c7g   shared       all35     0.185   0.000  0.164  0.207    0.089    1197       10
      g6     c7g   shared      size21     0.945   0.002  0.931  0.957    0.945    1197       10
      g6     c7g   shared    timing14     0.185   0.000  0.164  0.207    0.075    1197       10
      g6     c7g   shared       meta3     0.318   0.005  0.295  0.348    0.246    1197       10
      g6     c7g   shared  invariant3     0.196   0.007  0.178  0.227    0.121    1197       10
      g6     c7i   shared       all35     0.185   0.000  0.164  0.207    0.082    1198       10
      g6     c7i   shared      size21     0.934   0.002  0.920  0.947    0.933    1198       10
      g6     c7i   shared    timing14     0.185   0.000  0.164  0.207    0.082    1198       10
      g6     c7i   shared       meta3     0.311   0.002  0.286  0.341    0.232    1198       10
      g6     c7i   shared  invariant3     0.209   0.009  0.176  0.224    0.129    1198       10
      g6      g5   shared       all35     0.780   0.002  0.758  0.803    0.760    1199       10
      g6      g5   shared      size21     0.938   0.002  0.920  0.948    0.938    1199       10
      g6      g5   shared    timing14     0.445   0.001  0.416  0.471    0.339    1199       10
      g6      g5   shared       meta3     0.647   0.007  0.607  0.662    0.605    1199       10
      g6      g5   shared  invariant3     0.359   0.007  0.329  0.380    0.335    1199       10
      g6 laptopA   shared       all35     0.184   0.001  0.155  0.217    0.080     600       10
      g6 laptopA   shared      size21     0.955   0.003  0.935  0.968    0.955     600       10
      g6 laptopA   shared    timing14     0.183   0.000  0.153  0.215    0.079     600       10
      g6 laptopA   shared       meta3     0.303   0.003  0.265  0.340    0.222     600       10
      g6 laptopA   shared  invariant3     0.200   0.002  0.170  0.233    0.119     600       10
 laptopA     c6g   shared       all35     0.297   0.071  0.169  0.214    0.180    1197       10
 laptopA     c6g   shared      size21     0.938   0.002  0.925  0.951    0.938    1197       10
 laptopA     c6g   shared    timing14     0.188   0.000  0.167  0.211    0.095    1197       10
 laptopA     c6g   shared       meta3     0.250   0.010  0.219  0.267    0.183    1197       10
 laptopA     c6g   shared  invariant3     0.351   0.005  0.324  0.376    0.313    1197       10
 laptopA     c6i   shared       all35     0.694   0.028  0.629  0.683    0.665    1198       10
 laptopA     c6i   shared      size21     0.931   0.002  0.915  0.943    0.930    1198       10
 laptopA     c6i   shared    timing14     0.464   0.010  0.425  0.482    0.401    1198       10
 laptopA     c6i   shared       meta3     0.744   0.007  0.722  0.773    0.740    1198       10
 laptopA     c6i   shared  invariant3     0.457   0.004  0.427  0.483    0.439    1198       10
 laptopA     c7a   shared       all35     0.291   0.070  0.168  0.211    0.213    1198       10
 laptopA     c7a   shared      size21     0.940   0.003  0.927  0.954    0.940    1198       10
 laptopA     c7a   shared    timing14     0.184   0.000  0.162  0.205    0.140    1198       10
 laptopA     c7a   shared       meta3     0.295   0.006  0.265  0.316    0.244    1198       10
 laptopA     c7a   shared  invariant3     0.234   0.017  0.208  0.253    0.143    1198       10
 laptopA     c7g   shared       all35     0.305   0.071  0.170  0.214    0.184    1197       10
 laptopA     c7g   shared      size21     0.938   0.002  0.922  0.951    0.938    1197       10
 laptopA     c7g   shared    timing14     0.187   0.000  0.164  0.208    0.085    1197       10
 laptopA     c7g   shared       meta3     0.248   0.010  0.214  0.264    0.180    1197       10
 laptopA     c7g   shared  invariant3     0.330   0.009  0.308  0.358    0.298    1197       10
 laptopA     c7i   shared       all35     0.835   0.011  0.803  0.844    0.822    1198       10
 laptopA     c7i   shared      size21     0.928   0.001  0.912  0.940    0.928    1198       10
 laptopA     c7i   shared    timing14     0.561   0.013  0.527  0.583    0.496    1198       10
 laptopA     c7i   shared       meta3     0.817   0.003  0.797  0.840    0.820    1198       10
 laptopA     c7i   shared  invariant3     0.416   0.009  0.379  0.431    0.411    1198       10
 laptopA      g5   shared       all35     0.293   0.070  0.163  0.209    0.170    1199       10
 laptopA      g5   shared      size21     0.934   0.001  0.919  0.947    0.933    1199       10
 laptopA      g5   shared    timing14     0.186   0.000  0.163  0.209    0.083    1199       10
 laptopA      g5   shared       meta3     0.221   0.004  0.195  0.242    0.144    1199       10
 laptopA      g5   shared  invariant3     0.245   0.020  0.211  0.258    0.175    1199       10
 laptopA      g6   shared       all35     0.290   0.071  0.163  0.206    0.167    1198       10
 laptopA      g6   shared      size21     0.952   0.002  0.938  0.964    0.952    1198       10
 laptopA      g6   shared    timing14     0.184   0.000  0.162  0.205    0.079    1198       10
 laptopA      g6   shared       meta3     0.215   0.005  0.190  0.236    0.136    1198       10
 laptopA      g6   shared  invariant3     0.200   0.033  0.150  0.191    0.099    1198       10
```

## E4 leave-one-hardware-out

```
held_out  prompts feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     c6g disjoint       all35     0.907   0.004  0.889  0.922    0.905    1197       10
     c6g disjoint      size21     0.957   0.002  0.948  0.971    0.957    1197       10
     c6g disjoint    timing14     0.174   0.002  0.155  0.198    0.167    1197       10
     c6g disjoint       meta3     0.483   0.007  0.455  0.510    0.464    1197       10
     c6g disjoint  invariant3     0.420   0.003  0.391  0.451    0.412    1197       10
     c6i disjoint       all35     0.973   0.001  0.963  0.982    0.973    1198       10
     c6i disjoint      size21     0.949   0.002  0.938  0.962    0.949    1198       10
     c6i disjoint    timing14     0.385   0.004  0.352  0.407    0.385    1198       10
     c6i disjoint       meta3     0.708   0.004  0.689  0.738    0.712    1198       10
     c6i disjoint  invariant3     0.416   0.003  0.395  0.451    0.388    1198       10
     c7a disjoint       all35     0.863   0.008  0.833  0.875    0.855    1198       10
     c7a disjoint      size21     0.954   0.002  0.941  0.966    0.953    1198       10
     c7a disjoint    timing14     0.028   0.001  0.019  0.037    0.023    1198       10
     c7a disjoint       meta3     0.538   0.006  0.512  0.568    0.524    1198       10
     c7a disjoint  invariant3     0.379   0.004  0.348  0.402    0.332    1198       10
     c7g disjoint       all35     0.908   0.004  0.886  0.921    0.905    1197       10
     c7g disjoint      size21     0.955   0.001  0.941  0.965    0.955    1197       10
     c7g disjoint    timing14     0.194   0.001  0.173  0.216    0.104    1197       10
     c7g disjoint       meta3     0.527   0.003  0.500  0.555    0.480    1197       10
     c7g disjoint  invariant3     0.278   0.005  0.256  0.307    0.266    1197       10
     c7i disjoint       all35     0.980   0.001  0.972  0.988    0.980    1198       10
     c7i disjoint      size21     0.943   0.002  0.927  0.953    0.943    1198       10
     c7i disjoint    timing14     0.765   0.003  0.745  0.793    0.739    1198       10
     c7i disjoint       meta3     0.715   0.002  0.688  0.740    0.717    1198       10
     c7i disjoint  invariant3     0.380   0.006  0.361  0.414    0.378    1198       10
      g5 disjoint       all35     0.898   0.009  0.877  0.909    0.897    1199       10
      g5 disjoint      size21     0.949   0.001  0.936  0.961    0.949    1199       10
      g5 disjoint    timing14     0.365   0.001  0.339  0.392    0.228    1199       10
      g5 disjoint       meta3     0.633   0.006  0.609  0.661    0.614    1199       10
      g5 disjoint  invariant3     0.403   0.006  0.368  0.421    0.387    1199       10
      g6 disjoint       all35     0.973   0.002  0.963  0.982    0.973    1198       10
      g6 disjoint      size21     0.967   0.001  0.957  0.977    0.967    1198       10
      g6 disjoint    timing14     0.203   0.010  0.176  0.221    0.127    1198       10
      g6 disjoint       meta3     0.614   0.007  0.591  0.646    0.592    1198       10
      g6 disjoint  invariant3     0.366   0.004  0.336  0.387    0.317    1198       10
 laptopA disjoint       all35     0.930   0.003  0.907  0.947    0.930     600       10
 laptopA disjoint      size21     0.962   0.002  0.943  0.977    0.962     600       10
 laptopA disjoint    timing14     0.612   0.006  0.575  0.655    0.582     600       10
 laptopA disjoint       meta3     0.703   0.003  0.668  0.742    0.699     600       10
 laptopA disjoint  invariant3     0.467   0.006  0.433  0.510    0.452     600       10
     c6g   shared       all35     0.910   0.004  0.892  0.924    0.908    1197       10
     c6g   shared      size21     0.959   0.001  0.948  0.969    0.959    1197       10
     c6g   shared    timing14     0.184   0.006  0.165  0.211    0.172    1197       10
     c6g   shared       meta3     0.483   0.010  0.457  0.516    0.465    1197       10
     c6g   shared  invariant3     0.412   0.007  0.388  0.443    0.402    1197       10
     c6i   shared       all35     0.977   0.002  0.967  0.985    0.977    1198       10
     c6i   shared      size21     0.955   0.001  0.942  0.966    0.955    1198       10
     c6i   shared    timing14     0.385   0.005  0.351  0.407    0.386    1198       10
     c6i   shared       meta3     0.716   0.006  0.689  0.738    0.719    1198       10
     c6i   shared  invariant3     0.419   0.005  0.394  0.447    0.389    1198       10
     c7a   shared       all35     0.862   0.018  0.841  0.881    0.853    1198       10
     c7a   shared      size21     0.962   0.002  0.951  0.973    0.962    1198       10
     c7a   shared    timing14     0.030   0.001  0.021  0.041    0.024    1198       10
     c7a   shared       meta3     0.549   0.006  0.526  0.584    0.534    1198       10
     c7a   shared  invariant3     0.380   0.004  0.347  0.399    0.333    1198       10
     c7g   shared       all35     0.908   0.006  0.878  0.916    0.905    1197       10
     c7g   shared      size21     0.959   0.002  0.946  0.969    0.959    1197       10
     c7g   shared    timing14     0.193   0.001  0.173  0.216    0.104    1197       10
     c7g   shared       meta3     0.527   0.003  0.497  0.555    0.482    1197       10
     c7g   shared  invariant3     0.274   0.013  0.251  0.304    0.260    1197       10
     c7i   shared       all35     0.983   0.001  0.975  0.990    0.983    1198       10
     c7i   shared      size21     0.946   0.002  0.937  0.961    0.946    1198       10
     c7i   shared    timing14     0.768   0.005  0.744  0.793    0.743    1198       10
     c7i   shared       meta3     0.731   0.004  0.699  0.751    0.732    1198       10
     c7i   shared  invariant3     0.384   0.011  0.356  0.411    0.382    1198       10
      g5   shared       all35     0.873   0.012  0.855  0.891    0.871    1199       10
      g5   shared      size21     0.953   0.002  0.942  0.966    0.953    1199       10
      g5   shared    timing14     0.366   0.001  0.341  0.395    0.230    1199       10
      g5   shared       meta3     0.646   0.010  0.616  0.669    0.626    1199       10
      g5   shared  invariant3     0.404   0.009  0.376  0.431    0.388    1199       10
      g6   shared       all35     0.977   0.002  0.964  0.982    0.977    1198       10
      g6   shared      size21     0.975   0.001  0.967  0.984    0.975    1198       10
      g6   shared    timing14     0.222   0.049  0.174  0.219    0.144    1198       10
      g6   shared       meta3     0.630   0.013  0.613  0.669    0.606    1198       10
      g6   shared  invariant3     0.368   0.003  0.345  0.398    0.320    1198       10
 laptopA   shared       all35     0.937   0.006  0.910  0.950    0.937     600       10
 laptopA   shared      size21     0.967   0.001  0.952  0.980    0.967     600       10
 laptopA   shared    timing14     0.621   0.007  0.585  0.665    0.589     600       10
 laptopA   shared       meta3     0.700   0.005  0.653  0.728    0.696     600       10
 laptopA   shared  invariant3     0.469   0.005  0.413  0.500    0.455     600       10
```

## E7 hardware probe (label = hardware type)

```
feature_set                           mode  acc_mean  chance
      all35 pooled CV (session-confounded)     0.945   0.125
     size21 pooled CV (session-confounded)     0.132   0.125
   timing14 pooled CV (session-confounded)     0.936   0.125
      meta3 pooled CV (session-confounded)     0.568   0.125
 invariant3 pooled CV (session-confounded)     0.678   0.125
```

## E8 LOHO after unlabelled per-run calibration (prompt-disjoint)

```
calibration held_out feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     zscore      c6g       all35     0.878   0.004  0.859  0.896    0.859    1197       10
     zscore      c6g    timing14     0.825   0.004  0.801  0.844    0.790    1197       10
     zscore      c6i       all35     0.997   0.001  0.992  0.999    0.997    1198       10
     zscore      c6i    timing14     0.904   0.003  0.886  0.921    0.898    1198       10
     zscore      c7a       all35     0.999   0.001  1.000  1.000    0.999    1198       10
     zscore      c7a    timing14     0.856   0.002  0.835  0.874    0.830    1198       10
     zscore      c7g       all35     0.898   0.004  0.885  0.919    0.894    1197       10
     zscore      c7g    timing14     0.501   0.004  0.482  0.540    0.464    1197       10
     zscore      c7i       all35     0.998   0.000  0.994  1.000    0.998    1198       10
     zscore      c7i    timing14     0.791   0.006  0.776  0.821    0.753    1198       10
     zscore       g5       all35     0.986   0.002  0.979  0.992    0.986    1199       10
     zscore       g5    timing14     0.531   0.005  0.508  0.566    0.502    1199       10
     zscore       g6       all35     0.999   0.001  0.996  1.000    0.999    1198       10
     zscore       g6    timing14     0.639   0.007  0.608  0.664    0.633    1198       10
     zscore  laptopA       all35     0.993   0.001  0.987  0.998    0.993     600       10
     zscore  laptopA    timing14     0.872   0.004  0.847  0.900    0.872     600       10
 median_ipt      c6g       all35     0.857   0.001  0.837  0.876    0.825    1197       10
 median_ipt      c6g    timing14     0.661   0.002  0.632  0.687    0.645    1197       10
 median_ipt      c6i       all35     0.998   0.001  0.997  1.000    0.998    1198       10
 median_ipt      c6i    timing14     0.859   0.002  0.833  0.876    0.836    1198       10
 median_ipt      c7a       all35     0.858   0.002  0.838  0.876    0.824    1198       10
 median_ipt      c7a    timing14     0.809   0.002  0.786  0.830    0.770    1198       10
 median_ipt      c7g       all35     0.885   0.008  0.864  0.899    0.870    1197       10
 median_ipt      c7g    timing14     0.589   0.019  0.556  0.612    0.524    1197       10
 median_ipt      c7i       all35     0.918   0.003  0.903  0.931    0.916    1198       10
 median_ipt      c7i    timing14     0.638   0.005  0.606  0.664    0.608    1198       10
 median_ipt       g5       all35     0.998   0.001  0.997  1.000    0.998    1199       10
 median_ipt       g5    timing14     0.654   0.004  0.627  0.682    0.599    1199       10
 median_ipt       g6       all35     0.999   0.001  0.997  1.000    0.999    1198       10
 median_ipt       g6    timing14     0.956   0.005  0.951  0.972    0.956    1198       10
 median_ipt  laptopA       all35     0.984   0.001  0.972  0.992    0.984     600       10
 median_ipt  laptopA    timing14     0.807   0.004  0.777  0.840    0.796     600       10
```
