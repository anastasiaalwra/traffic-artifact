# Multi-hardware evaluation

Runs: c6g_r1, c6i_r1, c7a_r1, c7g_r1, c7i_r1, laptopA  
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
     c7i laptopA disjoint       all35     0.854   0.018  0.812  0.868    0.852     600       10
     c7i laptopA disjoint      size21     0.929   0.002  0.910  0.950    0.929     600       10
     c7i laptopA disjoint    timing14     0.661   0.005  0.617  0.692    0.607     600       10
     c7i laptopA disjoint       meta3     0.803   0.006  0.775  0.840    0.800     600       10
     c7i laptopA disjoint  invariant3     0.405   0.005  0.368  0.448    0.393     600       10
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
     c7i laptopA   shared       all35     0.870   0.019  0.840  0.897    0.870     600       10
     c7i laptopA   shared      size21     0.932   0.003  0.913  0.953    0.931     600       10
     c7i laptopA   shared    timing14     0.666   0.006  0.628  0.705    0.614     600       10
     c7i laptopA   shared       meta3     0.816   0.007  0.778  0.842    0.813     600       10
     c7i laptopA   shared  invariant3     0.422   0.003  0.383  0.465    0.411     600       10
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
```

## E4 leave-one-hardware-out

```
held_out  prompts feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     c6g disjoint       all35     0.763   0.004  0.728  0.796    0.717     599       10
     c6g disjoint      size21     0.956   0.002  0.937  0.970    0.956     599       10
     c6g disjoint    timing14     0.327   0.003  0.295  0.371    0.217     599       10
     c6g disjoint       meta3     0.488   0.005  0.442  0.521    0.430     599       10
     c6g disjoint  invariant3     0.443   0.005  0.402  0.482    0.433     599       10
     c6i disjoint       all35     0.988   0.002  0.977  0.995    0.988     599       10
     c6i disjoint      size21     0.928   0.003  0.903  0.947    0.928     599       10
     c6i disjoint    timing14     0.791   0.003  0.755  0.820    0.789     599       10
     c6i disjoint       meta3     0.754   0.003  0.721  0.790    0.754     599       10
     c6i disjoint  invariant3     0.371   0.004  0.329  0.402    0.353     599       10
     c7a disjoint       all35     0.499   0.003  0.457  0.536    0.495     599       10
     c7a disjoint      size21     0.947   0.003  0.930  0.963    0.947     599       10
     c7a disjoint    timing14     0.023   0.001  0.010  0.033    0.020     599       10
     c7a disjoint       meta3     0.480   0.007  0.441  0.519    0.456     599       10
     c7a disjoint  invariant3     0.326   0.004  0.280  0.359    0.248     599       10
     c7g disjoint       all35     0.704   0.006  0.664  0.739    0.646     598       10
     c7g disjoint      size21     0.944   0.003  0.920  0.960    0.944     598       10
     c7g disjoint    timing14     0.203   0.002  0.169  0.231    0.123     598       10
     c7g disjoint       meta3     0.490   0.004  0.448  0.528    0.452     598       10
     c7g disjoint  invariant3     0.297   0.006  0.254  0.328    0.309     598       10
     c7i disjoint       all35     0.974   0.003  0.965  0.988    0.975     600       10
     c7i disjoint      size21     0.930   0.002  0.908  0.950    0.929     600       10
     c7i disjoint    timing14     0.697   0.004  0.658  0.732    0.658     600       10
     c7i disjoint       meta3     0.749   0.007  0.718  0.790    0.745     600       10
     c7i disjoint  invariant3     0.392   0.007  0.345  0.427    0.385     600       10
 laptopA disjoint       all35     0.895   0.006  0.868  0.917    0.895     600       10
 laptopA disjoint      size21     0.952   0.002  0.933  0.968    0.951     600       10
 laptopA disjoint    timing14     0.664   0.004  0.628  0.705    0.645     600       10
 laptopA disjoint       meta3     0.707   0.004  0.678  0.752    0.699     600       10
 laptopA disjoint  invariant3     0.484   0.006  0.450  0.527    0.473     600       10
     c6g   shared       all35     0.766   0.007  0.725  0.793    0.719     599       10
     c6g   shared      size21     0.965   0.001  0.952  0.982    0.965     599       10
     c6g   shared    timing14     0.329   0.006  0.292  0.371    0.221     599       10
     c6g   shared       meta3     0.501   0.003  0.461  0.541    0.444     599       10
     c6g   shared  invariant3     0.442   0.008  0.392  0.474    0.431     599       10
     c6i   shared       all35     0.992   0.001  0.983  0.998    0.992     599       10
     c6i   shared      size21     0.936   0.003  0.922  0.958    0.936     599       10
     c6i   shared    timing14     0.794   0.006  0.760  0.823    0.794     599       10
     c6i   shared       meta3     0.761   0.004  0.728  0.795    0.761     599       10
     c6i   shared  invariant3     0.373   0.006  0.327  0.407    0.357     599       10
     c7a   shared       all35     0.496   0.003  0.451  0.531    0.493     599       10
     c7a   shared      size21     0.957   0.002  0.942  0.975    0.957     599       10
     c7a   shared    timing14     0.024   0.001  0.012  0.037    0.021     599       10
     c7a   shared       meta3     0.483   0.011  0.447  0.531    0.458     599       10
     c7a   shared  invariant3     0.326   0.004  0.289  0.367    0.244     599       10
     c7g   shared       all35     0.708   0.009  0.694  0.766    0.651     598       10
     c7g   shared      size21     0.948   0.003  0.930  0.967    0.948     598       10
     c7g   shared    timing14     0.203   0.002  0.172  0.242    0.124     598       10
     c7g   shared       meta3     0.510   0.004  0.467  0.545    0.468     598       10
     c7g   shared  invariant3     0.290   0.009  0.247  0.316    0.302     598       10
     c7i   shared       all35     0.977   0.003  0.963  0.988    0.977     600       10
     c7i   shared      size21     0.939   0.002  0.920  0.958    0.939     600       10
     c7i   shared    timing14     0.695   0.006  0.655  0.728    0.655     600       10
     c7i   shared       meta3     0.759   0.006  0.728  0.798    0.755     600       10
     c7i   shared  invariant3     0.393   0.006  0.358  0.437    0.386     600       10
 laptopA   shared       all35     0.885   0.009  0.873  0.922    0.883     600       10
 laptopA   shared      size21     0.959   0.003  0.940  0.972    0.959     600       10
 laptopA   shared    timing14     0.667   0.006  0.637  0.717    0.647     600       10
 laptopA   shared       meta3     0.719   0.006  0.692  0.762    0.713     600       10
 laptopA   shared  invariant3     0.491   0.010  0.445  0.525    0.483     600       10
```

## E5 LOHO accuracy vs number of training hardware types (prompt-disjoint)

```
feature_set  n_train_hw  mean   std  count
      all35           1 0.408 0.285     30
      all35           2 0.610 0.264     60
      all35           3 0.703 0.231     60
      all35           4 0.769 0.200     30
      all35           5 0.802 0.188      6
 invariant3           1 0.352 0.086     30
 invariant3           2 0.373 0.081     60
 invariant3           3 0.379 0.073     60
 invariant3           4 0.388 0.070     30
 invariant3           5 0.382 0.073      6
      meta3           1 0.459 0.218     30
      meta3           2 0.513 0.201     60
      meta3           3 0.559 0.169     60
      meta3           4 0.587 0.142     30
      meta3           5 0.612 0.143      6
     size21           1 0.923 0.010     30
     size21           2 0.933 0.009     60
     size21           3 0.939 0.010     60
     size21           4 0.943 0.010     30
     size21           5 0.942 0.012      6
   timing14           1 0.305 0.217     30
   timing14           2 0.363 0.237     60
   timing14           3 0.400 0.252     60
   timing14           4 0.427 0.265     30
   timing14           5 0.450 0.310      6
```

## E7 hardware probe (label = hardware type)

```
feature_set                           mode  acc_mean  chance
      all35 pooled CV (session-confounded)     0.938   0.167
     size21 pooled CV (session-confounded)     0.165   0.167
   timing14 pooled CV (session-confounded)     0.927   0.167
      meta3 pooled CV (session-confounded)     0.485   0.167
 invariant3 pooled CV (session-confounded)     0.691   0.167
```

## E8 LOHO after unlabelled per-run calibration (prompt-disjoint)

```
calibration held_out feature_set  acc_mean  acc_sd  ci_lo  ci_hi  f1_mean  n_test  n_seeds
     zscore      c6g       all35     0.908   0.006  0.876  0.925    0.901     599       10
     zscore      c6g    timing14     0.774   0.004  0.738  0.805    0.745     599       10
     zscore      c6i       all35     0.996   0.001  0.995  1.000    0.996     599       10
     zscore      c6i    timing14     0.903   0.002  0.881  0.925    0.901     599       10
     zscore      c7a       all35     1.000   0.001  1.000  1.000    1.000     599       10
     zscore      c7a    timing14     0.952   0.002  0.938  0.970    0.951     599       10
     zscore      c7g       all35     0.918   0.012  0.906  0.948    0.916     598       10
     zscore      c7g    timing14     0.564   0.011  0.522  0.602    0.529     598       10
     zscore      c7i       all35     0.994   0.001  0.983  0.998    0.994     600       10
     zscore      c7i    timing14     0.718   0.005  0.682  0.753    0.705     600       10
     zscore  laptopA       all35     0.993   0.001  0.987  0.998    0.993     600       10
     zscore  laptopA    timing14     0.832   0.004  0.802  0.863    0.833     600       10
 median_ipt      c6g       all35     0.849   0.001  0.820  0.876    0.813     599       10
 median_ipt      c6g    timing14     0.626   0.004  0.588  0.664    0.628     599       10
 median_ipt      c6i       all35     0.998   0.001  1.000  1.000    0.998     599       10
 median_ipt      c6i    timing14     0.888   0.003  0.860  0.908    0.875     599       10
 median_ipt      c7a       all35     0.918   0.011  0.876  0.928    0.913     599       10
 median_ipt      c7a    timing14     0.761   0.005  0.730  0.796    0.729     599       10
 median_ipt      c7g       all35     0.732   0.043  0.714  0.786    0.671     598       10
 median_ipt      c7g    timing14     0.583   0.017  0.555  0.640    0.515     598       10
 median_ipt      c7i       all35     0.915   0.006  0.882  0.928    0.914     600       10
 median_ipt      c7i    timing14     0.641   0.003  0.605  0.682    0.584     600       10
 median_ipt  laptopA       all35     0.982   0.001  0.968  0.990    0.982     600       10
 median_ipt  laptopA    timing14     0.806   0.002  0.772  0.835    0.798     600       10
```
